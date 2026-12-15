import sys, struct, re, collections
from compression import zstd
def lz4_block(src, size):
    dst = bytearray(); i = 0
    while i < len(src):
        tok = src[i]; i += 1
        lit = tok >> 4
        if lit == 15:
            while True:
                b = src[i]; i += 1; lit += b
                if b != 255: break
        dst += src[i:i+lit]; i += lit
        if i >= len(src): break
        off = src[i] | (src[i+1] << 8); i += 2
        ml = tok & 15
        if ml == 15:
            while True:
                b = src[i]; i += 1; ml += b
                if b != 255: break
        ml += 4
        s = len(dst) - off
        for k in range(ml): dst.append(dst[s + k])
    return bytes(dst)
data = open(sys.argv[1], 'rb').read()
assert data[:8] == b'<roblox!', data[:16]
p = 32; blobs = []; names = collections.Counter()
while p < len(data):
    name = data[p:p+4]; clen, ulen = struct.unpack('<II', data[p+4:p+12]); p += 16
    raw = data[p:p+(clen or ulen)]; p += clen or ulen
    if clen:
        body = zstd.decompress(raw) if raw[:4] == b'\x28\xb5\x2f\xfd' else lz4_block(raw, ulen)
    else:
        body = raw
    names[name] += 1; blobs.append(body)
    if name == b'END\x00': break
blob = b'\n'.join(blobs)
print('chunks', dict(names))
cls = collections.Counter(m.decode() for m in re.findall(rb'(?:Script|LocalScript|ModuleScript)\b', blob))
print('script class mentions', cls)
pats = {
 'require(number)': rb'require\s*\(\s*\d{5,}\s*\)',
 'getfenv/setfenv': rb'[gs]etfenv\s*\(',
 'loadstring': rb'loadstring\s*\(',
 'HttpService': rb'HttpService',
 'HttpGet/PostAsync': rb'(?:GetAsync|PostAsync|RequestAsync|HttpGet)\s*\(',
 'string.reverse/char obfuscation': rb'string\.(?:reverse|char)\s*\(',
 'TeleportService': rb'TeleportService',
 'InsertService/LoadAsset': rb'LoadAsset\s*\(',
 'MarketplaceService prompt': rb'Prompt\w*Purchase',
 'webhook/discord': rb'(?i)discord(?:app)?\.com/api/webhooks|webhook',
 'long hex/escape blob': rb'(?:\\\d{2,3}){40,}',
}
for k, pat in pats.items():
    hits = re.findall(pat, blob)
    print(f'{k:34s} {len(hits)}', [h[:80] for h in hits[:4]])
for m in re.finditer(rb'require\s*\(\s*(\d{5,})\s*\)', blob):
    print('REQUIRE ID', m.group(1).decode(), blob[max(0,m.start()-120):m.end()+40])
print('=== contexts')
for pat in (rb'HttpService[:.]\w+', rb'string\.(?:reverse|char)\s*\([^\n]{0,80}', rb'TeleportService[^\n]{0,100}', rb'HttpService\s*:\s*(?:GetAsync|PostAsync|RequestAsync)[^\n]{0,80}'):
    c = collections.Counter(m.group(0)[:110] for m in re.finditer(pat, blob))
    for k, v in c.most_common(8): print(v, k)
