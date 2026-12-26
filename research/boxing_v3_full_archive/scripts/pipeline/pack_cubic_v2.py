"""
Shoemake Cubic S^3 Bezier (Catmull-Rom on SO(3)) Adaptive Keyframe Compression.
Tests exact cubic quaternion reconstruction error vs full 60Hz real-mocap master!
"""
import os, json, math, struct, base64
import numpy as np
from scipy.spatial.transform import Rotation

BASE_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2"
LOWER_IDXS = [0, 9, 10, 11, 12, 13, 14]
UPPER_IDXS = [1, 2, 3, 4, 5, 6, 7, 8]
ALL_IDXS = list(range(15))
INV_SQRT2 = 1.0 / math.sqrt(2.0)

def unpack_full_clip(b64_str):
    raw = base64.b64decode(b64_str)
    nF = struct.unpack_from("<H", raw, 0)[0]
    off = 2
    pos = np.zeros((nF, 3), dtype=np.float64)
    quats = np.zeros((nF, 15, 4), dtype=np.float64)
    prot = np.zeros((nF, 4), dtype=np.float64)
    for f in range(nF):
        px, py, pz = struct.unpack_from("<hhh", raw, off); off += 6
        pos[f] = [px / 4096.0, py / 4096.0, pz / 4096.0]
        for j in range(15):
            qx, qy, qz, qw = struct.unpack_from("<hhhh", raw, off); off += 8
            q = np.array([qx, qy, qz, qw], dtype=np.float64) / 32767.0
            n = np.linalg.norm(q)
            quats[f, j] = q / n if n > 1e-6 else np.array([0,0,0,1.0])
        ldy, ldz, rdy, rdz = struct.unpack_from("<bbbb", raw, off); off += 4
        prot[f] = [ldy / 500.0, ldz / 500.0, rdy / 500.0, rdz / 500.0]
    return pos, quats, prot

def q_mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return np.array([
        aw*bx + ax*bw + ay*bz - az*by,
        aw*by - ax*bz + ay*bw + az*bx,
        aw*bz + ax*by - ay*bx + az*bw,
        aw*bw - ax*bx - ay*by - az*bz,
    ], dtype=np.float64)

def q_conj(q):
    return np.array([-q[0], -q[1], -q[2], q[3]], dtype=np.float64)

def q_log(q):
    # returns rotvec (3,) for unit quat q (assumes w >= 0)
    if q[3] < 0: q = -q
    v = q[:3]
    vn = np.linalg.norm(v)
    if vn < 1e-8:
        return 2.0 * v
    ang = 2.0 * math.atan2(vn, float(q[3]))
    return (ang / vn) * v

def q_exp(rv):
    ang = float(np.linalg.norm(rv))
    if ang < 1e-8:
        q = np.array([0.5*rv[0], 0.5*rv[1], 0.5*rv[2], 1.0])
        return q / np.linalg.norm(q)
    s = math.sin(0.5 * ang) / ang
    return np.array([rv[0]*s, rv[1]*s, rv[2]*s, math.cos(0.5 * ang)], dtype=np.float64)

def q_slerp(q0, q1, u):
    d = float(np.dot(q0, q1))
    if d < 0:
        q1 = -q1; d = -d
    if d > 0.9995:
        q = q0 + (q1 - q0) * u
        return q / np.linalg.norm(q)
    th = math.acos(min(1.0, d))
    s = math.sin(th)
    return (math.sin((1.0 - u) * th) * q0 + math.sin(u * th) * q1) / s

def q_ang_deg(q0, q1):
    return math.degrees(2.0 * math.acos(min(1.0, abs(float(np.dot(q0, q1))))))

def eval_cubic_s3(times, q_keys, t_query, looped=False):
    # Exact non-uniform Catmull-Rom -> Shoemake Cubic Bezier on S^3 (identical to our Luau decoder!)
    K = len(times)
    # Compute angular velocity tangents w_i at each key i in so(3)
    w = np.zeros((K, 3), dtype=np.float64)
    for i in range(K):
        if i == 0:
            if looped and K >= 3:
                dt0 = max(times[-1] - times[-2], 1e-4)
                dt1 = max(times[1] - times[0], 1e-4)
                c0 = q_log(q_mul(q_conj(q_keys[-2]), q_keys[0])) / dt0
                c1 = q_log(q_mul(q_conj(q_keys[0]), q_keys[1])) / dt1
                w[i] = 0.5 * (c0 + c1)
            else:
                dt1 = max(times[1] - times[0], 1e-4)
                w[i] = q_log(q_mul(q_conj(q_keys[0]), q_keys[1])) / dt1
        elif i == K - 1:
            if looped and K >= 3:
                w[i] = w[0]
            else:
                dt0 = max(times[-1] - times[-2], 1e-4)
                w[i] = q_log(q_mul(q_conj(q_keys[-2]), q_keys[-1])) / dt0
        else:
            dt0 = max(times[i] - times[i-1], 1e-4)
            dt1 = max(times[i+1] - times[i], 1e-4)
            c0 = q_log(q_mul(q_conj(q_keys[i-1]), q_keys[i])) / dt0
            c1 = q_log(q_mul(q_conj(q_keys[i]), q_keys[i+1])) / dt1
            # Non-uniform Catmull-Rom chord blend
            w[i] = (dt1 * c0 + dt0 * c1) / (dt0 + dt1)

    out = np.zeros((len(t_query), 4), dtype=np.float64)
    seg = 0
    for idx, t in enumerate(t_query):
        while seg < K - 2 and t > times[seg + 1]:
            seg += 1
        t0, t1 = times[seg], times[seg + 1]
        dt = max(t1 - t0, 1e-5)
        u = min(1.0, max(0.0, (t - t0) / dt))
        q0, q1 = q_keys[seg], q_keys[seg + 1]
        a = q_mul(q0, q_exp((dt / 3.0) * w[seg]))
        b = q_mul(q1, q_exp((-dt / 3.0) * w[seg + 1]))
        # De Casteljau cubic Bezier on S^3
        p01 = q_slerp(q0, a, u)
        p12 = q_slerp(a, b, u)
        p23 = q_slerp(b, q1, u)
        p012 = q_slerp(p01, p12, u)
        p123 = q_slerp(p12, p23, u)
        out[idx] = q_slerp(p012, p123, u)
    return out

def eval_cubic_vec3(times, v_keys, t_query, looped=False):
    K = len(times)
    v = np.zeros((K, 3), dtype=np.float64)
    for i in range(K):
        if i == 0:
            if looped and K >= 3:
                c0 = (v_keys[0] - v_keys[-2]) / max(times[-1] - times[-2], 1e-4)
                c1 = (v_keys[1] - v_keys[0]) / max(times[1] - times[0], 1e-4)
                v[i] = 0.5 * (c0 + c1)
            else:
                v[i] = (v_keys[1] - v_keys[0]) / max(times[1] - times[0], 1e-4)
        elif i == K - 1:
            v[i] = v[0] if (looped and K >= 3) else (v_keys[-1] - v_keys[-2]) / max(times[-1] - times[-2], 1e-4)
        else:
            dt0 = max(times[i] - times[i-1], 1e-4); dt1 = max(times[i+1] - times[i], 1e-4)
            c0 = (v_keys[i] - v_keys[i-1]) / dt0; c1 = (v_keys[i+1] - v_keys[i]) / dt1
            v[i] = (dt1 * c0 + dt0 * c1) / (dt0 + dt1)
    out = np.zeros((len(t_query), 3), dtype=np.float64)
    seg = 0
    for idx, t in enumerate(t_query):
        while seg < K - 2 and t > times[seg + 1]: seg += 1
        t0, t1 = times[seg], times[seg + 1]; dt = max(t1 - t0, 1e-5)
        u = min(1.0, max(0.0, (t - t0) / dt))
        u2 = u*u; u3 = u2*u
        h00 = 2*u3 - 3*u2 + 1; h10 = u3 - 2*u2 + u; h01 = -2*u3 + 3*u2; h11 = u3 - u2
        out[idx] = h00*v_keys[seg] + h10*(dt*v[seg]) + h01*v_keys[seg+1] + h11*(dt*v[seg+1])
    return out

def pack_q32(q):
    q = q / np.linalg.norm(q)
    k = int(np.argmax(np.abs(q)))
    if q[k] < 0: q = -q
    others = [q[i] for i in range(4) if i != k]
    c = [int(np.clip(round(((v / INV_SQRT2) * 0.5 + 0.5) * 1022.0), 0, 1022)) for v in others]
    return (k << 30) | (c[0] << 20) | (c[1] << 10) | c[2]

def compress_cubic(pos, quats, prot, active, forced, looped, ang_tol=2.2, pos_tol=0.025, max_keys=28):
    nF = len(pos)
    t_all = np.arange(nF, dtype=np.float64)
    kept = sorted(set([0, nF - 1] + [f for f in forced if 0 <= f < nF]))
    # Seed midpoints if too sparse initially
    if len(kept) < 4 and nF >= 8:
        kept = sorted(set(kept + [nF // 3, (2 * nF) // 3]))

    while len(kept) < min(max_keys, nF):
        tk = np.array(kept, dtype=np.float64)
        p_rec = eval_cubic_vec3(tk, pos[kept], t_all, looped=looped) if 0 in active else None
        q_recs = {j: eval_cubic_s3(tk, quats[kept, j], t_all, looped=looped) for j in active}

        worst_score = 0.0
        worst_f = -1
        for f in range(nF):
            if f in kept: continue
            p_err = float(np.linalg.norm(pos[f] - p_rec[f])) / pos_tol if p_rec is not None else 0.0
            a_err = 0.0
            for j in active:
                deg = q_ang_deg(quats[f, j], q_recs[j][f])
                if deg > a_err: a_err = deg
            sc = max(a_err / ang_tol, p_err)
            if sc > worst_score:
                worst_score = sc; worst_f = f
        if worst_score <= 1.0 or worst_f < 0:
            break
        kept.append(worst_f); kept.sort()

    # Final exact error report
    tk = np.array(kept, dtype=np.float64)
    q_recs = {j: eval_cubic_s3(tk, quats[kept, j], t_all, looped=looped) for j in active}
    max_deg = max(q_ang_deg(quats[f, j], q_recs[j][f]) for f in range(nF) for j in active)
    return kept, max_deg

with open(os.path.join(BASE_DIR, "boxing_v2_clips.json"), "r", encoding="utf-8") as f:
    src = json.load(f)

fps = src["fps"]
packed_clips = []
total_b64 = 0
total_keys = 0

for c in src["clips"]:
    pos, quats, prot = unpack_full_clip(c["data"])
    nF = len(pos)
    mask = c["mask"]
    active = LOWER_IDXS if mask == "LOWER" else (UPPER_IDXS if mask == "UPPER" else ALL_IDXS)
    # Seed key visual moments (markers + midpoint) without forcing redundant close frames
    forced = []
    for m in c["markers"]:
        if m["name"] in ("HitStart", "HitEnd", "IFrameStart", "CanvasImpact"):
            forced.append(int(round(m["t"] * fps)))
    tol = 2.8 if nF > 60 else 2.2
    cap = 46 if nF > 75 else (34 if nF > 55 else 20)
    kept, max_deg = compress_cubic(pos, quats, prot, active, forced, c["looped"], ang_tol=tol, pos_tol=0.025, max_keys=cap)

    mask_code = 1 if mask == "LOWER" else (2 if mask == "UPPER" else 0)
    buf = bytearray()
    buf += struct.pack("<HHB", len(kept), nF, mask_code)
    for f in kept:
        buf += struct.pack("<H", f)
        if mask_code != 2:
            px, py, pz = np.clip(np.round(pos[f] * 4096.0), -32767, 32767).astype(np.int16)
            buf += struct.pack("<hhh", int(px), int(py), int(pz))
        for j in active:
            buf += struct.pack("<I", pack_q32(quats[f, j]))
        if mask_code != 1:
            vals = [int(np.clip(round(prot[f, k] * 500.0), -127, 127)) for k in range(4)]
            buf += struct.pack("<bbbb", *vals)
    b64 = base64.b64encode(bytes(buf)).decode("ascii")
    total_b64 += len(b64); total_keys += len(kept)
    print(f"  {c['name']:16s} | {nF:3d}f -> {len(kept):2d} cubic keys | maxErr={max_deg:4.2f}deg | b64={len(b64):4d} chars")
    packed_clips.append({
        "name": c["name"], "duration": c["duration"], "priority": c["priority"],
        "looped": c["looped"], "mask": c["mask"], "markers": c["markers"], "data": b64,
    })

print(f"\nTOTAL CUBIC S3: 21 clips | {total_keys} control keys | {total_b64/1024:.2f} KB Base64 ({total_b64} chars)!")

# Split cleanly into 2 tiny Luau modules (~10 KB each!)
def write_mod(mod_name, subset):
    lines = [
        "--!strict",
        f"-- Boxing Suite V2 Real-MoCap Cubic S^3 Control Keys ({mod_name}).",
        "-- Sources: OSU ACCAD Male2 (CC BY 3.0) + CMU MoCap 90_16 (Public Domain).",
        f"local {mod_name} = {{",
        "\tFPS = 60,",
        "\tCLIPS = {",
    ]
    for c in subset:
        m_str = ", ".join(f'{{ t = {m["t"]:.4f}, name = "{m["name"]}", value = "{m["value"]}" }}' for m in c["markers"])
        mk = f'"{c["mask"]}"' if c["mask"] else "nil"
        lines.append(f'\t\t{{ name = "{c["name"]}", duration = {c["duration"]:.4f}, priority = "{c["priority"]}", looped = {"true" if c["looped"] else "false"}, mask = {mk}, markers = {{ {m_str} }}, data = "{c["data"]}" }},')
    lines.append("\t},")
    lines.append("}")
    lines.append(f"return {mod_name}")
    p = os.path.join(BASE_DIR, f"{mod_name}.luau")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {p} ({os.path.getsize(p)/1024:.2f} KB)")

write_mod("BoxingClipDataA", packed_clips[:11])
write_mod("BoxingClipDataB", packed_clips[11:])
