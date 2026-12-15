--!nocheck
-- SkitKit.Faces :: expression name -> decal. Faces swap on a single frame, timed to the stressed word.
-- To use your own faces, replace the ids below (or add new names). Nothing else needs to change.

local Faces = {}

Faces.IDS = {
	angry = "rbxassetid://72136773669088",
	cry = "rbxassetid://71264785180749",
	deadpan = "rbxassetid://87419374123426",
	dizzy = "rbxassetid://120297191764899",
	glare = "rbxassetid://112363398415228",
	goofy = "rbxassetid://116957107098758",
	grin = "rbxassetid://102920098285819",
	happy = "rbxassetid://99269715066808",
	laugh = "rbxassetid://130426740442088",
	neutral = "rbxassetid://90939797256697",
	relieved = "rbxassetid://124497486136058",
	scream = "rbxassetid://107577197057949",
	shocked = "rbxassetid://132584945989293",
	smug = "rbxassetid://88542194569730",
	sneeze = "rbxassetid://134688196937883",
	sneeze_windup = "rbxassetid://70565098306552",
	suspicious = "rbxassetid://126423879004688",
	terrified = "rbxassetid://116385134514260",
	yell = "rbxassetid://101459465883140",
}

-- per-character overrides: Faces.CAST.Dad = { glare = "rbxassetid://..." }
Faces.CAST = {}

function Faces.decal(head)
	local d = head:FindFirstChild("face")
	if not (d and d:IsA("Decal")) then
		for _, c in head:GetChildren() do -- a custom-named face decal on the front
			if c:IsA("Decal") and c.Face == Enum.NormalId.Front then
				c.Name = "face"
				return c
			end
		end
	end
	if not (d and d:IsA("Decal")) then
		d = Instance.new("Decal")
		d.Name = "face"
		d.Face = Enum.NormalId.Front
		d.Parent = head
	end
	return d
end

function Faces.set(rig, name, castName)
	if not name then
		return
	end
	local id = (Faces.CAST[castName] and Faces.CAST[castName][name]) or Faces.IDS[name] or name
	local d = rig._faceDecal or Faces.decal(rig.parts.Head)
	rig._faceDecal = d
	if d.Texture ~= id then
		d.Texture = id
	end
end

return Faces
