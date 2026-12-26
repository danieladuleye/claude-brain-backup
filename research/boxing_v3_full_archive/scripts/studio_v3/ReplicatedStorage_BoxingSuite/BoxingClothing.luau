--!strict
-- Hand-Drawn 2D Boxing Clothing & Gender-Adaptive R15 Attire System (`BoxingClothing`).
-- Automatically detects Female vs Male R15 avatars (4-tier pipeline + instant HUD toggle) and applies:
--   - Classic Pro Satin Boxing Trunks (Red / Blue) + Boxing Boots on every fighter
--   - Female Athletic Scoop-Neck + Y-Racerback Sports Bra on female avatars
--   - Universal Skin-Tone-Adaptive Hand-Painted Muscular Torso on male avatars (warm glaze, zero gray mud)
-- Renders LIVE in unsaved Studio places via EditableImage -> per-face Decal.TextureContent (ZIndex 1 Pants, 2 Shirt),
-- and also supports published 585x559 Classic Shirt/Pants AssetIds when configured.

local AssetService = game:GetService("AssetService")
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

export type AttireMode = "Female" | "Male"
export type CornerTheme = "Red" | "Blue"

local BoxingClothing = {}

BoxingClothing.PUBLISHED_IDS = {
	MaleShirt = "",
	FemaleShirt = "",
	TrunksRed = "",
	TrunksBlue = "",
}

local KNOWN_FEMALE_TORSOS: { [number]: boolean } = {
	[86499666] = true, [48474356] = true, [48474394] = true,
	[13253939876] = true, [4637151279] = true, [2492674027] = true,
	[301827774] = true, [301827929] = true,
}
local KNOWN_FEMALE_LIMBS: { [number]: boolean } = {
	[86499698] = true, [86499716] = true, [86499753] = true, [86499793] = true,
}
local KNOWN_MALE_TORSOS: { [number]: boolean } = {
	[86500008] = true, [27112025] = true, [376532000] = true,
}
local FEMALE_PATTERNS = {
	"%f[%a]woman%f[%A]", "%f[%a]women%f[%A]", "%f[%a]girl%f[%A]", "%f[%a]female%f[%A]",
	"%f[%a]lady%f[%A]", "%f[%a]fem%f[%A]", "%f[%a]doll%f[%A]", "%f[%a]princess%f[%A]",
	"%f[%a]queen%f[%A]", "%f[%a]cindy%f[%A]", "%f[%a]claire%f[%A]", "%f[%a]serena%f[%A]",
	"%f[%a]linlin%f[%A]", "%f[%a]summer%f[%A]", "%f[%a]olivia%f[%A]",
}
local MALE_PATTERNS = {
	"%f[%a]man%f[%A]", "%f[%a]boy%f[%A]", "%f[%a]male%f[%A]", "%f[%a]guy%f[%A]",
	"%f[%a]gentleman%f[%A]", "%f[%a]king%f[%A]", "%f[%a]oakley%f[%A]",
}
local nameCache: { [number]: AttireMode | "Unknown" } = {}

local function classifyAssetName(assetId: number): AttireMode | "Unknown"
	if assetId <= 0 then return "Unknown" end
	if nameCache[assetId] then return nameCache[assetId] end
	local ok, info = pcall(function()
		return MarketplaceService:GetProductInfo(assetId, Enum.InfoType.Asset)
	end)
	if not ok or not info or typeof(info.Name) ~= "string" then return "Unknown" end
	local lower = string.lower(info.Name)
	local res: AttireMode | "Unknown" = "Unknown"
	for _, pat in FEMALE_PATTERNS do
		if string.find(lower, pat) then res = "Female"; break end
	end
	if res == "Unknown" then
		for _, pat in MALE_PATTERNS do
			if string.find(lower, pat) then res = "Male"; break end
		end
	end
	nameCache[assetId] = res
	return res
end

function BoxingClothing.DetectAttireMode(character: Model, player: Player?): AttireMode
	if player then
		local ov = player:GetAttribute("BoxerAttireOverride")
		if ov == "Female" or ov == "Male" then return ov end
	end
	local charOv = character:GetAttribute("BoxerAttire")
	if charOv == "Female" or charOv == "Male" then return charOv end

	local hum = character:FindFirstChildOfClass("Humanoid")
	local desc: HumanoidDescription? = nil
	if hum then
		local ok, d = pcall(function() return hum:GetAppliedDescription() end)
		if ok and d then desc = d end
	end
	if not desc and player and player.UserId > 0 then
		local ok, d = pcall(function() return Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId) end)
		if ok and d then desc = d end
	end
	if desc then
		if KNOWN_FEMALE_TORSOS[desc.Torso] then return "Female" end
		if KNOWN_MALE_TORSOS[desc.Torso] then return "Male" end
		local fLimbs = 0
		for _, id in { desc.LeftArm, desc.RightArm, desc.LeftLeg, desc.RightLeg } do
			if KNOWN_FEMALE_LIMBS[id] then fLimbs += 1 end
		end
		if fLimbs >= 2 then return "Female" end
		if desc.Torso > 0 then
			local cls = classifyAssetName(desc.Torso)
			if cls ~= "Unknown" then return cls end
		end
	end

	local ut = character:FindFirstChild("UpperTorso")
	if ut and ut:IsA("MeshPart") then
		local mid = string.lower(ut.MeshId)
		if string.find(mid, "woman") or string.find(mid, "girl") then return "Female" end
		if (ut.Size.X / math.max(ut.Size.Y, 0.01)) < 1.05 and ut.Size.X < 1.72 then return "Female" end
	end
	return "Male"
end

type PixelCanvas = { w: number, h: number, buf: buffer }

local function makeCanvas(w: number, h: number): PixelCanvas
	return { w = w, h = h, buf = buffer.create(w * h * 4) }
end

local function blendPx(c: PixelCanvas, x: number, y: number, r: number, g: number, b: number, a: number)
	if x < 0 or x >= c.w or y < 0 or y >= c.h or a <= 0.002 then return end
	local idx = (y * c.w + x) * 4
	local dr = buffer.readu8(c.buf, idx)
	local dg = buffer.readu8(c.buf, idx + 1)
	local db = buffer.readu8(c.buf, idx + 2)
	local da = buffer.readu8(c.buf, idx + 3) / 255
	local ao = a + da * (1 - a)
	if ao <= 1e-4 then return end
	local inv = 1 / ao
	buffer.writeu8(c.buf, idx,     math.clamp(math.floor((r * a + dr * da * (1 - a)) * inv + 0.5), 0, 255))
	buffer.writeu8(c.buf, idx + 1, math.clamp(math.floor((g * a + dg * da * (1 - a)) * inv + 0.5), 0, 255))
	buffer.writeu8(c.buf, idx + 2, math.clamp(math.floor((b * a + db * da * (1 - a)) * inv + 0.5), 0, 255))
	buffer.writeu8(c.buf, idx + 3, math.clamp(math.floor(ao * 255 + 0.5), 0, 255))
end

local function setPx(c: PixelCanvas, x: number, y: number, r: number, g: number, b: number, a: number)
	if x < 0 or x >= c.w or y < 0 or y >= c.h then return end
	local idx = (y * c.w + x) * 4
	buffer.writeu8(c.buf, idx,     math.clamp(math.floor(r + 0.5), 0, 255))
	buffer.writeu8(c.buf, idx + 1, math.clamp(math.floor(g + 0.5), 0, 255))
	buffer.writeu8(c.buf, idx + 2, math.clamp(math.floor(b + 0.5), 0, 255))
	buffer.writeu8(c.buf, idx + 3, math.clamp(math.floor(a + 0.5), 0, 255))
end

local function paintBlob(c: PixelCanvas, cx: number, cy: number, rx: number, ry: number, angDeg: number, aPeak: number, r: number, g: number, b: number)
	local rad = math.rad(angDeg)
	local ca, sa = math.cos(rad), math.sin(rad)
	local pad = math.ceil(math.max(rx, ry) * 2.2)
	local x0, x1 = math.max(0, math.floor(cx - pad)), math.min(c.w - 1, math.ceil(cx + pad))
	local y0, y1 = math.max(0, math.floor(cy - pad)), math.min(c.h - 1, math.ceil(cy + pad))
	for y = y0, y1 do
		local dy = y - cy
		for x = x0, x1 do
			local dx = x - cx
			local ux = (dx * ca + dy * sa) / math.max(rx, 0.5)
			local uy = (-dx * sa + dy * ca) / math.max(ry, 0.5)
			local r2 = ux * ux + uy * uy
			if r2 < 4.5 then
				blendPx(c, x, y, r, g, b, math.exp(-0.85 * r2) * aPeak)
			end
		end
	end
end

local function paintStroke(c: PixelCanvas, pts: { { number } }, width: number, aPeak: number, r: number, g: number, b: number)
	local nSeg = #pts - 1
	local minX, maxX, minY, maxY = c.w, 0, c.h, 0
	for _, p in pts do
		minX = math.min(minX, p[1]); maxX = math.max(maxX, p[1])
		minY = math.min(minY, p[2]); maxY = math.max(maxY, p[2])
	end
	local pad = math.ceil(width * 2.5)
	local x0, x1 = math.max(0, math.floor(minX - pad)), math.min(c.w - 1, math.ceil(maxX + pad))
	local y0, y1 = math.max(0, math.floor(minY - pad)), math.min(c.h - 1, math.ceil(maxY + pad))
	for y = y0, y1 do
		for x = x0, x1 do
			local bestD = 1e6
			local bestT = 0
			for i = 1, nSeg do
				local p0, p1 = pts[i], pts[i + 1]
				local vx, vy = p1[1] - p0[1], p1[2] - p0[2]
				local l2 = math.max(vx * vx + vy * vy, 1e-4)
				local pr = math.clamp(((x - p0[1]) * vx + (y - p0[2]) * vy) / l2, 0, 1)
				local dx, dy = x - (p0[1] + pr * vx), y - (p0[2] + pr * vy)
				local d = math.sqrt(dx * dx + dy * dy)
				if d < bestD then
					bestD = d
					bestT = (i - 1 + pr) / nSeg
				end
			end
			if bestD < width * 2.2 then
				local taper = math.max(math.sin(bestT * math.pi), 0) ^ 0.45
				local hw = math.max(width * (0.45 + 0.55 * taper), 0.5)
				local m = math.exp(-((bestD / hw) ^ 2)) * aPeak * (0.4 + 0.6 * taper)
				blendPx(c, x, y, r, g, b, m)
			end
		end
	end
end

local cachedContent: { [string]: Content } = {}

local function finalizeCanvas(key: string, c: PixelCanvas): Content?
	if cachedContent[key] then return cachedContent[key] end
	local ok, img = pcall(function()
		return AssetService:CreateEditableImage({ Size = Vector2.new(c.w, c.h) })
	end)
	if not ok or not img then return nil end
	img:WritePixelsBuffer(Vector2.zero, Vector2.new(c.w, c.h), c.buf)
	local content: Content = Content.fromObject(img)
	local okOpaque, status, opaque = pcall(function()
		return AssetService:CreateDataModelContentAsync(content)
	end)
	if okOpaque and status == Enum.CreateContentResult.Success and typeof(opaque) == "Content" then
		content = opaque
		pcall(function() img:Destroy() end)
	end
	cachedContent[key] = content
	return content
end

local THEMES = {
	Red = {
		deep = { 62, 9, 14 }, mid = { 148, 22, 28 }, hi = { 204, 44, 48 }, spec = { 242, 118, 112 },
		trim = { 232, 214, 178 }, wb = { 28, 28, 34 }, wbh = { 56, 56, 66 }, boot = { 34, 34, 40 },
		bra  = { 152, 24, 32 },
	},
	Blue = {
		deep = { 12, 24, 52 }, mid = { 28, 56, 108 }, hi = { 52, 92, 156 }, spec = { 138, 176, 224 },
		trim = { 232, 228, 218 }, wb = { 22, 26, 36 }, wbh = { 48, 56, 74 }, boot = { 28, 32, 42 },
		bra  = { 30, 58, 112 },
	},
}

local function satinColor(pal: any, v: number): (number, number, number)
	local t = math.clamp(v, 0, 1)
	if t < 0.45 then
		local u = t / 0.45
		return pal.deep[1] + (pal.mid[1] - pal.deep[1]) * u,
			pal.deep[2] + (pal.mid[2] - pal.deep[2]) * u,
			pal.deep[3] + (pal.mid[3] - pal.deep[3]) * u
	elseif t < 0.80 then
		local u = (t - 0.45) / 0.35
		return pal.mid[1] + (pal.hi[1] - pal.mid[1]) * u,
			pal.mid[2] + (pal.hi[2] - pal.mid[2]) * u,
			pal.mid[3] + (pal.hi[3] - pal.mid[3]) * u
	else
		local u = (t - 0.80) / 0.20
		return pal.hi[1] + (pal.spec[1] - pal.hi[1]) * u,
			pal.hi[2] + (pal.spec[2] - pal.hi[2]) * u,
			pal.hi[3] + (pal.spec[3] - pal.hi[3]) * u
	end
end

local function getMaleUpperTile(face: string): Content?
	local key = "Male_" .. face
	if cachedContent[key] then return cachedContent[key] end
	local sr, sg, sb = 36, 9, 7
	local dr, dg, db = 22, 5, 4
	local hr, hg, hb = 255, 242, 224

	if face == "Front" then
		local c = makeCanvas(64, 48)
		local cx = 32
		paintBlob(c, 2, 24, 6, 22, 0, 0.24, sr, sg, sb)
		paintBlob(c, 62, 24, 6, 22, 0, 0.24, sr, sg, sb)
		paintBlob(c, cx, 3.5, 4, 2.5, 0, 0.36, dr, dg, db)
		for _, s in { -1, 1 } do
			paintStroke(c, { { cx + s*4.5, 4.5 }, { cx + s*14, 3.2 }, { cx + s*24, 3.0 } }, 1.2, 0.26, hr, hg, hb)
			paintStroke(c, { { cx + s*5, 6.0 }, { cx + s*14, 4.8 }, { cx + s*23, 4.5 } }, 1.4, 0.28, sr, sg, sb)
		end
		paintStroke(c, { { cx, 7 }, { cx, 14 }, { cx, 21 } }, 1.8, 0.36, dr, dg, db)
		for _, s in { -1, 1 } do
			paintBlob(c, cx + s*14, 12, 10.5, 5.2, s * -6, 0.23, hr, hg, hb)
			paintBlob(c, cx + s*12.5, 10.5, 5, 2.3, s * -8, 0.25, 255, 250, 240)
			paintStroke(c, { { cx + s*2.5, 20.5 }, { cx + s*13, 21.8 }, { cx + s*23.5, 19.0 }, { cx + s*27.5, 11.5 } }, 1.4, 0.46, dr, dg, db)
			for k, ry in { 25, 29, 33 } do
				local ox = cx + s * (24 - (k - 1))
				paintStroke(c, { { ox + s*4, ry - 1.2 }, { ox - s*3.5, ry + 1.5 } }, 1.1, 0.19, hr, hg, hb)
				paintStroke(c, { { ox + s*4, ry + 0.5 }, { ox - s*3.5, ry + 3.0 } }, 1.0, 0.28, sr, sg, sb)
			end
		end
		paintStroke(c, { { cx, 23 }, { cx, 33 }, { cx, 42 } }, 1.3, 0.32, sr, sg, sb)
		for _, s in { -1, 1 } do
			paintStroke(c, { { cx + s*14.5, 23 }, { cx + s*15.5, 31 }, { cx + s*13.5, 41 } }, 1.6, 0.28, sr, sg, sb)
			local shift = if s == 1 then 0.8 else 0
			for _, ay in { 26.2 + shift, 33.2 + shift, 39.8 + shift } do
				paintBlob(c, cx + s*7.2, ay - 0.7, 5.2, 2.5, s * -4, 0.23, hr, hg, hb)
				paintStroke(c, { { cx + s*1.5, ay + 2.0 }, { cx + s*7.2, ay + 2.7 }, { cx + s*13, ay + 1.8 } }, 1.0, 0.36, dr, dg, db)
			end
			paintBlob(c, cx + s*20, 36.5, 4.5, 6.2, s * -16, 0.18, hr, hg, hb)
		end
		paintBlob(c, cx, 41.5, 1.4, 1.8, 0, 0.36, dr, dg, db)
		return finalizeCanvas(key, c)
	elseif face == "Back" then
		local c = makeCanvas(64, 48)
		local cx = 32
		paintStroke(c, { { cx, 4 }, { cx, 24 }, { cx, 42 } }, 1.8, 0.38, dr, dg, db)
		for _, s in { -1, 1 } do
			paintBlob(c, cx + s*8, 6.5, 7.5, 4.5, s * 18, 0.22, hr, hg, hb)
			paintBlob(c, cx + s*17, 14, 8, 5.5, s * -16, 0.21, hr, hg, hb)
			paintStroke(c, { { cx + s*7, 20 }, { cx + s*18, 21 }, { cx + s*27, 15 } }, 1.3, 0.36, dr, dg, db)
			paintBlob(c, cx + s*22, 25, 8, 9, s * 22, 0.23, hr, hg, hb)
			paintBlob(c, cx + s*5, 35, 3.4, 7, 0, 0.20, hr, hg, hb)
		end
		return finalizeCanvas(key, c)
	else
		local c = makeCanvas(32, 48)
		paintBlob(c, 16, 7, 9, 6, 0, 0.30, sr, sg, sb)
		paintBlob(c, 16, 20, 8, 11, 0, 0.19, hr, hg, hb)
		paintBlob(c, 16, 37, 8, 6, 0, 0.17, hr, hg, hb)
		return finalizeCanvas(key, c)
	end
end

local function getFemaleBraTile(face: string, theme: CornerTheme): Content?
	local key = "FemaleBra_" .. theme .. "_" .. face
	if cachedContent[key] then return cachedContent[key] end
	local pal = THEMES[theme] or THEMES.Red
	local br, bg, bb = pal.bra[1], pal.bra[2], pal.bra[3]
	local tr, tg, tb = pal.trim[1], pal.trim[2], pal.trim[3]
	local sr, sg, sb = 36, 9, 7

	local function drawFabricPixel(c: PixelCanvas, x: number, y: number, w: number, isBand: boolean, isTrim: boolean)
		local u = (x - w * 0.5) / math.max(w * 0.5, 1)
		local shade = 0.84 + 0.22 * math.cos(u * math.pi * 0.45)
		if isTrim then
			setPx(c, x, y, tr * shade, tg * shade, tb * shade, 255)
		elseif isBand then
			local rib = 0.85 + 0.16 * (0.5 + 0.5 * math.sin(x * 1.57))
			setPx(c, x, y, br * 0.76 * rib, bg * 0.76 * rib, bb * 0.76 * rib, 255)
		else
			setPx(c, x, y, br * shade, bg * shade, bb * shade, 255)
		end
	end

	if face == "Front" then
		local c = makeCanvas(64, 48)
		local cx = 32
		for y = 0, 31 do
			for x = 0, 63 do
				local nu = (x - cx) / 14.5
				local neckY = if math.abs(x - cx) < 14.5 then (11.0 - 11.0 * nu * nu) else 0
				local armL = 13.0 * (math.clamp((8.0 - x) / 8.0, 0, 1) ^ 1.35)
				local armR = 13.0 * (math.clamp((x - 56.0) / 8.0, 0, 1) ^ 1.35)
				local topB = math.max(neckY, math.max(armL, armR))
				if y >= topB then
					local isBand = (y >= 25 and y <= 31)
					local isTrim = (y == 25 or y == 31 or math.abs(y - topB) < 1.3)
					drawFabricPixel(c, x, y, 64, isBand, isTrim)
				end
			end
		end
		for _, s in { -1, 1 } do
			paintBlob(c, cx + s*11, 17.5, 8, 4.2, s * -8, 0.20, 255, 210, 210)
			paintStroke(c, { { cx + s*3, 23.5 }, { cx + s*12, 24.4 }, { cx + s*22, 22.0 } }, 1.4, 0.40, br * 0.45, bg * 0.45, bb * 0.45)
			paintStroke(c, { { cx + s*13, 34 }, { cx + s*12, 41 } }, 1.1, 0.15, sr, sg, sb)
		end
		paintBlob(c, cx, 18, 3, 4.5, 0, 0.28, br * 0.45, bg * 0.45, bb * 0.45)
		for y = 27, 29 do for x = 27, 36 do setPx(c, x, y, tr, tg, tb, 255) end end
		for k = 0, 2 do
			for x = 0, 63 do blendPx(c, x, 32 + k, sr, sg, sb, (3 - k) * 0.10) end
		end
		return finalizeCanvas(key, c)
	elseif face == "Back" then
		local c = makeCanvas(64, 48)
		local cx = 32
		for y = 0, 31 do
			local t = math.clamp(y / 15.0, 0, 1)
			local ts = t * t * (3 - 2 * t)
			local cL = 12.5 * (1 - ts) + cx * ts
			local cR = 51.5 * (1 - ts) + cx * ts
			local hw = 4.8 * (1 - ts) + 6.8 * ts
			for x = 0, 63 do
				local sd = math.abs(x - cx) / 32.0
				local bandTop = 20.0 - 7.0 * (sd ^ 1.6)
				local inStr = (math.abs(x - cL) <= hw) or (math.abs(x - cR) <= hw)
				local inBandArea = y >= bandTop
				if inStr or inBandArea then
					local isBand = (y >= 25 and y <= 31)
					local edgeStr = inStr and (math.abs(math.abs(x - cL) - hw) < 1.1 or math.abs(math.abs(x - cR) - hw) < 1.1)
					local edgeBand = inBandArea and not inStr and (y - bandTop < 1.3)
					local isTrim = (y == 25 or y == 31 or edgeStr or edgeBand)
					drawFabricPixel(c, x, y, 64, isBand, isTrim)
				end
			end
		end
		for k = 0, 2 do
			for x = 0, 63 do blendPx(c, x, 32 + k, sr, sg, sb, (3 - k) * 0.10) end
		end
		return finalizeCanvas(key, c)
	elseif face == "Top" then
		local c = makeCanvas(64, 32)
		for y = 0, 31 do
			for x = 0, 63 do
				if (x >= 8 and x <= 17) or (x >= 46 and x <= 55) then
					local isTrim = (x == 8 or x == 17 or x == 46 or x == 55)
					drawFabricPixel(c, x, y, 64, false, isTrim)
				end
			end
		end
		return finalizeCanvas(key, c)
	else
		local c = makeCanvas(32, 48)
		for y = 13, 31 do
			for x = 0, 31 do
				drawFabricPixel(c, x, y, 32, y >= 25, y == 13 or y == 25 or y == 31)
			end
		end
		for k = 0, 2 do
			for x = 0, 31 do blendPx(c, x, 32 + k, sr, sg, sb, (3 - k) * 0.10) end
		end
		return finalizeCanvas(key, c)
	end
end

local function getTrunksTile(partKind: string, face: string, theme: CornerTheme): Content?
	local key = "Trunks_" .. theme .. "_" .. partKind .. "_" .. face
	if cachedContent[key] then return cachedContent[key] end
	local pal = THEMES[theme] or THEMES.Red
	local sr, sg, sb = 36, 9, 7

	if partKind == "UpperTorsoLip" then
		local w = if face == "Front" or face == "Back" then 64 else 32
		local c = makeCanvas(w, 48)
		for x = 0, w - 1 do
			blendPx(c, x, 41, sr, sg, sb, 0.14)
			blendPx(c, x, 42, sr, sg, sb, 0.30)
			setPx(c, x, 43, pal.trim[1], pal.trim[2], pal.trim[3], 255)
			for y = 44, 47 do
				local gather = 0.5 + 0.5 * math.sin(x * 1.1)
				local puff = 0.4 + 0.6 * math.sin(((y - 44) % 2.5) / 2.5 * math.pi)
				local t = math.clamp(0.3 + 0.45 * puff + 0.25 * gather, 0, 1)
				setPx(c, x, y, pal.wb[1] + (pal.wbh[1] - pal.wb[1]) * t, pal.wb[2] + (pal.wbh[2] - pal.wb[2]) * t, pal.wb[3] + (pal.wbh[3] - pal.wb[3]) * t, 255)
			end
		end
		if face == "Front" then
			for y = 45, 47 do for x = 22, 41 do setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255) end end
			for y = 46, 47 do for x = 23, 40 do setPx(c, x, y, pal.mid[1], pal.mid[2], pal.mid[3], 255) end end
		end
		return finalizeCanvas(key, c)
	elseif partKind == "LowerTorso" then
		local w = if face == "Front" or face == "Back" then 64 else 32
		local c = makeCanvas(w, 16)
		for y = 0, 15 do
			for x = 0, w - 1 do
				if y <= 7 then
					if y == 7 then
						setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255)
					else
						local gather = 0.5 + 0.5 * math.sin(x * 1.1)
						local puff = math.sin(((y % 2.4) / 2.4) * math.pi)
						local t = math.clamp(0.25 + 0.55 * puff + 0.2 * gather, 0, 1)
						setPx(c, x, y, pal.wb[1] + (pal.wbh[1] - pal.wb[1]) * t, pal.wb[2] + (pal.wbh[2] - pal.wb[2]) * t, pal.wb[3] + (pal.wbh[3] - pal.wb[3]) * t, 255)
					end
				else
					local u = x / math.max(w, 1)
					local v = (y - 8) / 8
					local sat = 0.50 + math.sin(u * math.pi * 4 + v) * 0.16 + math.sin(u * math.pi) * 0.14
					local r, g, b = satinColor(pal, sat)
					local fk = if y == 8 then 0.65 elseif y == 9 then 0.85 else 1.0
					setPx(c, x, y, r * fk, g * fk, b * fk, 255)
				end
			end
		end
		if face == "Front" then
			for y = 0, 5 do for x = 22, 41 do setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255) end end
			for y = 0, 4 do for x = 23, 40 do setPx(c, x, y, pal.mid[1] * 0.88, pal.mid[2] * 0.88, pal.mid[3] * 0.88, 255) end end
			for y = 1, 3 do for x = 26, 37 do setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255) end end
			for x = 28, 35 do setPx(c, x, 2, pal.wb[1], pal.wb[2], pal.wb[3], 255) end
		elseif face == "Left" or face == "Right" then
			for y = 8, 15 do
				for x = 11, 20 do setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255) end
				for x = 12, 19 do setPx(c, x, y, pal.wb[1] * 1.2, pal.wb[2] * 1.2, pal.wb[3] * 1.2, 255) end
				for x = 15, 16 do setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255) end
			end
		end
		return finalizeCanvas(key, c)
	elseif partKind == "UpperLeg" then
		local c = makeCanvas(32, 32)
		local hemY = 27
		local isOuter = (face == "Outer")
		local isInner = (face == "Inner")
		for y = 0, 31 do
			for x = 0, 31 do
				if y <= hemY then
					local u = x / 32
					local v = y / hemY
					local sat = 0.50 + math.sin(u * math.pi * 3.5 + v * 1.4) * 0.18 + math.sin(u * math.pi) * 0.14 - (if isInner then 0.20 else 0)
					local r, g, b = satinColor(pal, sat)
					if y >= hemY - 1 then
						setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255)
					else
						setPx(c, x, y, r, g, b, 255)
					end
				elseif y <= hemY + 2 then
					blendPx(c, x, y, sr, sg, sb, (hemY + 3 - y) * 0.10)
				end
			end
		end
		if isOuter then
			for y = 0, hemY - 2 do
				local mod = 0.90 + 0.10 * math.sin(y * 0.35)
				for x = 11, 20 do setPx(c, x, y, pal.trim[1] * mod, pal.trim[2] * mod, pal.trim[3] * mod, 255) end
				for x = 12, 19 do setPx(c, x, y, pal.wb[1] * 1.25 * mod, pal.wb[2] * 1.25 * mod, pal.wb[3] * 1.25 * mod, 255) end
				for x = 15, 16 do setPx(c, x, y, pal.trim[1] * mod, pal.trim[2] * mod, pal.trim[3] * mod, 255) end
			end
			for y = 20, hemY do
				local t = (y - 20) / 7.0
				local halfCut = 4.2 * (t ^ 0.85)
				for x = 10, 22 do
					local d = math.abs(x - 16)
					if d < halfCut then
						setPx(c, x, y, 0, 0, 0, 0)
					elseif d < halfCut + 1.6 then
						setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255)
					end
				end
			end
		end
		return finalizeCanvas(key, c)
	elseif partKind == "LowerLeg" then
		local c = makeCanvas(32, 24)
		for y = 11, 23 do
			for x = 0, 31 do
				if y <= 15 then
					local isStripe = (y == 12 or y == 14)
					if isStripe then setPx(c, x, y, pal.mid[1], pal.mid[2], pal.mid[3], 255)
					else setPx(c, x, y, 234, 230, 222, 255) end
				elseif y == 16 then
					setPx(c, x, y, pal.trim[1], pal.trim[2], pal.trim[3], 255)
				else
					local sh = 0.84 + 0.22 * math.sin((x / 32) * math.pi)
					setPx(c, x, y, pal.boot[1] * sh, pal.boot[2] * sh, pal.boot[3] * sh, 255)
				end
			end
		end
		if face == "Front" then
			for _, ly in { 18, 20, 22 } do
				for x = 13, 18 do setPx(c, x, ly, pal.trim[1], pal.trim[2], pal.trim[3], 255) end
			end
		end
		return finalizeCanvas(key, c)
	end
	return nil
end

local function clearBoxingDecals(character: Model)
	for _, desc in character:GetDescendants() do
		if desc:IsA("Decal") and desc:GetAttribute("_BoxingCloth") == true then
			desc:Destroy()
		end
	end
end

local function stampDecal(part: BasePart, face: Enum.NormalId, content: Content?, zIndex: number)
	if not content then return end
	local d = Instance.new("Decal")
	d.Name = "BoxingCloth_" .. face.Name .. "_" .. tostring(zIndex)
	d.Face = face
	d.ZIndex = zIndex
	d.TextureContent = content
	d:SetAttribute("_BoxingCloth", true)
	d.Parent = part
end

function BoxingClothing.Apply(character: Model, themeOpt: CornerTheme?, forceModeOpt: AttireMode?, playerOpt: Player?): AttireMode
	local theme: CornerTheme = themeOpt or "Red"
	local mode: AttireMode = forceModeOpt or BoxingClothing.DetectAttireMode(character, playerOpt)
	character:SetAttribute("BoxerAttireApplied", mode)
	character:SetAttribute("BoxerThemeApplied", theme)

	for _, child in character:GetChildren() do
		if child:IsA("Shirt") or child:IsA("Pants") or child:IsA("ShirtGraphic") then
			child:Destroy()
		end
	end
	clearBoxingDecals(character)

	local pubPants = if theme == "Blue" then BoxingClothing.PUBLISHED_IDS.TrunksBlue else BoxingClothing.PUBLISHED_IDS.TrunksRed
	local pubShirt = if mode == "Female" then BoxingClothing.PUBLISHED_IDS.FemaleShirt else BoxingClothing.PUBLISHED_IDS.MaleShirt
	if pubPants ~= "" and pubShirt ~= "" then
		local pants = Instance.new("Pants")
		pants.Name = "BoxingTrunks"
		pants.PantsTemplate = pubPants
		pants.Parent = character

		local shirt = Instance.new("Shirt")
		shirt.Name = if mode == "Female" then "BoxingSportsBra" else "BoxingMuscleTorso"
		shirt.ShirtTemplate = pubShirt
		shirt.Parent = character
		return mode
	end

	local ut = character:FindFirstChild("UpperTorso") :: BasePart?
	local lt = character:FindFirstChild("LowerTorso") :: BasePart?
	local lul = character:FindFirstChild("LeftUpperLeg") :: BasePart?
	local rul = character:FindFirstChild("RightUpperLeg") :: BasePart?
	local lll = character:FindFirstChild("LeftLowerLeg") :: BasePart?
	local rll = character:FindFirstChild("RightLowerLeg") :: BasePart?
	local lf = character:FindFirstChild("LeftFoot") :: BasePart?
	local rf = character:FindFirstChild("RightFoot") :: BasePart?

	if ut then
		stampDecal(ut, Enum.NormalId.Front, getTrunksTile("UpperTorsoLip", "Front", theme), 1)
		stampDecal(ut, Enum.NormalId.Back,  getTrunksTile("UpperTorsoLip", "Back", theme), 1)
		stampDecal(ut, Enum.NormalId.Left,  getTrunksTile("UpperTorsoLip", "Left", theme), 1)
		stampDecal(ut, Enum.NormalId.Right, getTrunksTile("UpperTorsoLip", "Right", theme), 1)
	end
	if lt then
		stampDecal(lt, Enum.NormalId.Front, getTrunksTile("LowerTorso", "Front", theme), 1)
		stampDecal(lt, Enum.NormalId.Back,  getTrunksTile("LowerTorso", "Back", theme), 1)
		stampDecal(lt, Enum.NormalId.Left,  getTrunksTile("LowerTorso", "Left", theme), 1)
		stampDecal(lt, Enum.NormalId.Right, getTrunksTile("LowerTorso", "Right", theme), 1)
	end
	if lul then
		stampDecal(lul, Enum.NormalId.Front, getTrunksTile("UpperLeg", "Front", theme), 1)
		stampDecal(lul, Enum.NormalId.Back,  getTrunksTile("UpperLeg", "Back", theme), 1)
		stampDecal(lul, Enum.NormalId.Left,  getTrunksTile("UpperLeg", "Outer", theme), 1)
		stampDecal(lul, Enum.NormalId.Right, getTrunksTile("UpperLeg", "Inner", theme), 1)
	end
	if rul then
		stampDecal(rul, Enum.NormalId.Front, getTrunksTile("UpperLeg", "Front", theme), 1)
		stampDecal(rul, Enum.NormalId.Back,  getTrunksTile("UpperLeg", "Back", theme), 1)
		stampDecal(rul, Enum.NormalId.Right, getTrunksTile("UpperLeg", "Outer", theme), 1)
		stampDecal(rul, Enum.NormalId.Left,  getTrunksTile("UpperLeg", "Inner", theme), 1)
	end
	for _, ll in { lll, rll } do
		if ll then
			stampDecal(ll, Enum.NormalId.Front, getTrunksTile("LowerLeg", "Front", theme), 1)
			stampDecal(ll, Enum.NormalId.Back,  getTrunksTile("LowerLeg", "Back", theme), 1)
			stampDecal(ll, Enum.NormalId.Left,  getTrunksTile("LowerLeg", "Side", theme), 1)
			stampDecal(ll, Enum.NormalId.Right, getTrunksTile("LowerLeg", "Side", theme), 1)
		end
	end
	local pal = THEMES[theme] or THEMES.Red
	local bootCol = Color3.fromRGB(pal.boot[1], pal.boot[2], pal.boot[3])
	for _, ft in { lf, rf } do
		if ft then ft.Color = bootCol end
	end

	if ut then
		if mode == "Female" then
			stampDecal(ut, Enum.NormalId.Front, getFemaleBraTile("Front", theme), 2)
			stampDecal(ut, Enum.NormalId.Back,  getFemaleBraTile("Back", theme), 2)
			stampDecal(ut, Enum.NormalId.Left,  getFemaleBraTile("Left", theme), 2)
			stampDecal(ut, Enum.NormalId.Right, getFemaleBraTile("Right", theme), 2)
			stampDecal(ut, Enum.NormalId.Top,   getFemaleBraTile("Top", theme), 2)
		else
			stampDecal(ut, Enum.NormalId.Front, getMaleUpperTile("Front"), 2)
			stampDecal(ut, Enum.NormalId.Back,  getMaleUpperTile("Back"), 2)
			stampDecal(ut, Enum.NormalId.Left,  getMaleUpperTile("Side"), 2)
			stampDecal(ut, Enum.NormalId.Right, getMaleUpperTile("Side"), 2)
		end
	end

	return mode
end

return BoxingClothing