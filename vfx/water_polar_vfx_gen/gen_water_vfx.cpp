// Standalone C++17 Polar Coordinates Stylized Water VFX Texture Generator
// Implements the 5-step Polar Coordinates VFX pipeline:
//   1. Paint overlapping silky horizontal ribbons with varying brush pressure
//   2. Apply 0-degree horizontal motion blur (seamless wrap along U)
//   3. Rectangular-to-Polar coordinate wrap
//   4. Organic Liquify/Twirl displacement warp
//   5. Levels crush + clean alpha anti-aliasing -> crisp RGBA transparent PNG
//
// Outputs (1024x1024 RGBA transparent PNGs):
//   - water_ring_polar.png        (silky concentric ripple ring)
//   - water_splash_burst_polar.png (radial feathered impact splash ring)
//   - water_foam_crown_4x4.png    (4x4 stylized cartoon foam puff flipbook)
//   - water_droplet_teardrop.png  (glossy tapered water droplet streak)
//
// Build (MSVC):   cl /O2 /std:c++17 /EHsc gen_water_vfx.cpp
// Build (g++/clang++): g++ -O3 -std=c++17 gen_water_vfx.cpp -o gen_water_vfx

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

namespace {

constexpr double PI = 3.14159265358979323846;

inline double clamp01(double v) {
    return v < 0.0 ? 0.0 : (v > 1.0 ? 1.0 : v);
}

inline double smoothstep(double e0, double e1, double x) {
    double t = clamp01((x - e0) / (e1 - e0));
    return t * t * (3.0 - 2.0 * t);
}

// Deterministic 2D value noise + fBM for organic cartoon silhouettes
inline uint32_t hash2d(int x, int y, uint32_t seed) {
    uint32_t h = static_cast<uint32_t>(x) * 374761393u
               + static_cast<uint32_t>(y) * 668265263u
               + seed * 1442695041u;
    h = (h ^ (h >> 13)) * 1274126177u;
    return h ^ (h >> 16);
}

inline double valNoise(double x, double y, uint32_t seed) {
    int xi = static_cast<int>(std::floor(x));
    int yi = static_cast<int>(std::floor(y));
    double tx = x - xi;
    double ty = y - yi;
    tx = tx * tx * (3.0 - 2.0 * tx);
    ty = ty * ty * (3.0 - 2.0 * ty);
    auto sample = [&](int ix, int iy) {
        return (hash2d(ix, iy, seed) & 0xFFFF) / 65535.0;
    };
    double c00 = sample(xi, yi);
    double c10 = sample(xi + 1, yi);
    double c01 = sample(xi, yi + 1);
    double c11 = sample(xi + 1, yi + 1);
    double a = c00 * (1.0 - tx) + c10 * tx;
    double b = c01 * (1.0 - tx) + c11 * tx;
    return a * (1.0 - ty) + b * ty;
}

inline double fbm(double x, double y, uint32_t seed, int octaves = 4) {
    double sum = 0.0, amp = 0.5, norm = 0.0;
    for (int i = 0; i < octaves; ++i) {
        sum += amp * valNoise(x, y, seed + static_cast<uint32_t>(i * 97));
        norm += amp;
        x *= 2.03;
        y *= 2.03;
        amp *= 0.5;
    }
    return sum / norm;
}

// Minimal self-contained uncompressed-DEFLATE PNG writer (zero external dependencies)
uint32_t crc32Update(uint32_t crc, const uint8_t* data, size_t len) {
    static uint32_t table[256];
    static bool init = false;
    if (!init) {
        for (uint32_t n = 0; n < 256; ++n) {
            uint32_t c = n;
            for (int k = 0; k < 8; ++k) {
                c = (c & 1u) ? (0xEDB88320u ^ (c >> 1)) : (c >> 1);
            }
            table[n] = c;
        }
        init = true;
    }
    uint32_t c = crc ^ 0xFFFFFFFFu;
    for (size_t i = 0; i < len; ++i) {
        c = table[(c ^ data[i]) & 0xFFu] ^ (c >> 8);
    }
    return c ^ 0xFFFFFFFFu;
}

void writeBE32(std::vector<uint8_t>& out, uint32_t v) {
    out.push_back(static_cast<uint8_t>((v >> 24) & 0xFF));
    out.push_back(static_cast<uint8_t>((v >> 16) & 0xFF));
    out.push_back(static_cast<uint8_t>((v >> 8) & 0xFF));
    out.push_back(static_cast<uint8_t>(v & 0xFF));
}

void writeChunk(std::vector<uint8_t>& out, const char type[4], const std::vector<uint8_t>& payload) {
    writeBE32(out, static_cast<uint32_t>(payload.size()));
    size_t typePos = out.size();
    for (int i = 0; i < 4; ++i) out.push_back(static_cast<uint8_t>(type[i]));
    out.insert(out.end(), payload.begin(), payload.end());
    uint32_t crc = crc32Update(0, out.data() + typePos, 4 + payload.size());
    writeBE32(out, crc);
}

bool saveRGBA_PNG(const std::string& path, int w, int h, const std::vector<uint8_t>& rgba) {
    std::vector<uint8_t> raw;
    raw.reserve(static_cast<size_t>(h) * (1 + static_cast<size_t>(w) * 4));
    for (int y = 0; y < h; ++y) {
        raw.push_back(0); // filter type None
        const uint8_t* row = rgba.data() + static_cast<size_t>(y) * w * 4;
        raw.insert(raw.end(), row, row + static_cast<size_t>(w) * 4);
    }

    // Wrap raw scanlines in valid zlib stream using stored (non-compressed) DEFLATE blocks
    std::vector<uint8_t> zlib;
    zlib.push_back(0x78); // CMF: DEFLATE, 32K window
    zlib.push_back(0x01); // FLG: fastest, valid FCHECK

    uint32_t s1 = 1, s2 = 0;
    for (uint8_t b : raw) {
        s1 = (s1 + b) % 65521u;
        s2 = (s2 + s1) % 65521u;
    }

    size_t offset = 0;
    while (offset < raw.size()) {
        size_t chunk = std::min<size_t>(65535, raw.size() - offset);
        uint8_t bfinal = (offset + chunk >= raw.size()) ? 1 : 0;
        zlib.push_back(bfinal); // BFINAL | BTYPE=00 (stored)
        uint16_t len = static_cast<uint16_t>(chunk);
        uint16_t nlen = static_cast<uint16_t>(~len);
        zlib.push_back(static_cast<uint8_t>(len & 0xFF));
        zlib.push_back(static_cast<uint8_t>((len >> 8) & 0xFF));
        zlib.push_back(static_cast<uint8_t>(nlen & 0xFF));
        zlib.push_back(static_cast<uint8_t>((nlen >> 8) & 0xFF));
        zlib.insert(zlib.end(), raw.begin() + offset, raw.begin() + offset + chunk);
        offset += chunk;
    }
    writeBE32(zlib, (s2 << 16) | s1);

    std::vector<uint8_t> png = {137, 80, 78, 71, 13, 10, 26, 10};
    std::vector<uint8_t> ihdr;
    writeBE32(ihdr, static_cast<uint32_t>(w));
    writeBE32(ihdr, static_cast<uint32_t>(h));
    ihdr.push_back(8); // bit depth
    ihdr.push_back(6); // color type RGBA
    ihdr.push_back(0); // compression
    ihdr.push_back(0); // filter
    ihdr.push_back(0); // interlace
    writeChunk(png, "IHDR", ihdr);
    writeChunk(png, "IDAT", zlib);
    writeChunk(png, "IEND", {});

    std::ofstream ofs(path, std::ios::binary);
    if (!ofs) return false;
    ofs.write(reinterpret_cast<const char*>(png.data()), static_cast<std::streamsize>(png.size()));
    return static_cast<bool>(ofs);
}

struct Ribbon {
    double centerV;
    double halfThick;
    double wobbleAmp;
    double freq1, phase1;
    double freq2, phase2;
    double weight;
};

// Reusable Polar Coordinates generator (Steps 1 -> 5)
std::vector<uint8_t> buildPolarRing(
    int N,
    const std::vector<Ribbon>& ribbons,
    int blurRadius,
    double liquifyR,
    double twirlAmp,
    double radialSpikes,
    double levelLow,
    double levelHigh
) {
    std::vector<double> src(static_cast<size_t>(N) * N, 0.0);
    for (int y = 0; y < N; ++y) {
        double v = static_cast<double>(y) / (N - 1);
        for (int x = 0; x < N; ++x) {
            double u = static_cast<double>(x) / N;
            double ang = u * 2.0 * PI;
            double acc = 0.0;
            for (const auto& r : ribbons) {
                double wobble = std::sin(ang * r.freq1 + r.phase1) * r.wobbleAmp
                              + std::sin(ang * r.freq2 + r.phase2) * (r.wobbleAmp * 0.45);
                double pressure = 0.50 + 0.50 * (
                    0.62 * std::sin(ang * (r.freq1 + 1.0) + r.phase2)
                  + 0.38 * std::cos(ang * r.freq2 - r.phase1)
                );
                double dist = std::abs(v - (r.centerV + wobble));
                double thick = r.halfThick * (0.50 + 0.72 * pressure);
                if (dist < thick) {
                    double t = 1.0 - dist / thick;
                    acc += (t * t * (3.0 - 2.0 * t)) * r.weight * (0.42 + 0.58 * pressure);
                }
            }
            if (radialSpikes > 0.0) {
                // High-energy splash streaks fanning outward from the main ring
                double streak = std::pow(0.5 + 0.5 * std::sin(ang * 14.0 + 0.6 * std::sin(ang * 5.0)), 3.0);
                double streak2 = std::pow(0.5 + 0.5 * std::cos(ang * 23.0 + 1.4), 4.0);
                double env = smoothstep(0.42, 0.65, v) * (1.0 - smoothstep(0.68, 0.94, v));
                acc += radialSpikes * env * (0.65 * streak + 0.45 * streak2);
            }
            src[static_cast<size_t>(y) * N + x] = std::min(1.0, acc);
        }
    }

    // Step 2: 0-degree horizontal motion blur (seamless wrap around U)
    std::vector<double> blurred(static_cast<size_t>(N) * N, 0.0);
    for (int y = 0; y < N; ++y) {
        size_t row = static_cast<size_t>(y) * N;
        for (int x = 0; x < N; ++x) {
            double sum = 0.0, wsum = 0.0;
            for (int k = -blurRadius; k <= blurRadius; ++k) {
                double w = 1.0 - static_cast<double>(std::abs(k)) / (blurRadius + 1);
                int sx = (x + k + N * 4) % N;
                sum += src[row + sx] * w;
                wsum += w;
            }
            blurred[row + x] = sum / wsum;
        }
    }

    // Steps 3, 4, 5: Rectangular-to-Polar + Liquify/Twirl + Levels crush
    std::vector<uint8_t> rgba(static_cast<size_t>(N) * N * 4, 0);
    double half = (N - 1) * 0.5;
    for (int py = 0; py < N; ++py) {
        double ny = (py - half) / half;
        for (int px = 0; px < N; ++px) {
            double nx = (px - half) / half;
            double r0 = std::sqrt(nx * nx + ny * ny);
            double a0 = std::atan2(ny, nx);

            double warpR = r0 + liquifyR * (
                0.65 * std::sin(a0 * 3.0 + 0.7) + 0.35 * std::cos(a0 * 5.0 - 1.2)
            );
            double warpA = a0 + twirlAmp * std::exp(-std::pow((r0 - 0.70) * 4.0, 2.0))
                         * std::sin(a0 * 2.0 + 0.5);

            double alpha = 0.0;
            if (warpR >= 0.02 && warpR <= 0.98) {
                double u = std::fmod(warpA / (2.0 * PI) + 10.0, 1.0);
                double fx = u * N;
                double fy = warpR * (N - 1);
                int x0 = static_cast<int>(std::floor(fx)) % N;
                int x1 = (x0 + 1) % N;
                int y0 = std::clamp(static_cast<int>(std::floor(fy)), 0, N - 1);
                int y1 = std::clamp(y0 + 1, 0, N - 1);
                double tx = fx - std::floor(fx);
                double ty = fy - y0;
                double c00 = blurred[static_cast<size_t>(y0) * N + x0];
                double c10 = blurred[static_cast<size_t>(y0) * N + x1];
                double c01 = blurred[static_cast<size_t>(y1) * N + x0];
                double c11 = blurred[static_cast<size_t>(y1) * N + x1];
                double val = (c00 * (1.0 - tx) + c10 * tx) * (1.0 - ty)
                           + (c01 * (1.0 - tx) + c11 * tx) * ty;
                val = clamp01((val - levelLow) / (levelHigh - levelLow));
                alpha = std::pow(val, 0.85) * smoothstep(0.98, 0.90, r0);
            }

            size_t idx = (static_cast<size_t>(py) * N + px) * 4;
            rgba[idx + 0] = 255;
            rgba[idx + 1] = 255;
            rgba[idx + 2] = 255;
            rgba[idx + 3] = static_cast<uint8_t>(std::round(clamp01(alpha) * 255.0));
        }
    }
    return rgba;
}

// Stylized 4x4 cartoon foam puff flipbook (bubbly multi-circle cel cloud dissolving smoothly across 16 frames)
std::vector<uint8_t> buildFoamFlipbook4x4(int N) {
    std::vector<uint8_t> rgba(static_cast<size_t>(N) * N * 4, 0);
    int cell = N / 4;
    // 6 overlapping cartoon bubble puffs forming a lush stylized cloud silhouette
    const double bx[6] = { 0.00, -0.26,  0.27, -0.16,  0.18,  0.02 };
    const double by[6] = { 0.02,  0.08,  0.10, -0.20, -0.18,  0.24 };
    const double br[6] = { 0.34,  0.24,  0.25,  0.22,  0.21,  0.22 };

    for (int frame = 0; frame < 16; ++frame) {
        int gx = frame % 4;
        int gy = frame / 4;
        double t = frame / 15.0; // 0 = plump expanding foam cloud, 1 = airy fading wisps
        double grow = 0.62 + 0.56 * std::sin(std::pow(t, 0.72) * PI * 0.65);
        double holeAmt = smoothstep(0.18, 0.92, t);

        for (int cy = 0; cy < cell; ++cy) {
            double ny = (cy - (cell - 1) * 0.5) / ((cell - 1) * 0.5);
            for (int cx = 0; cx < cell; ++cx) {
                double nx = (cx - (cell - 1) * 0.5) / ((cell - 1) * 0.5);
                double r = std::sqrt(nx * nx + ny * ny);

                // Smooth union of expanding bubbly puffs drifting gently outward over time
                double bestSdf = -10.0;
                for (int b = 0; b < 6; ++b) {
                    double drift = 1.0 + t * 0.42;
                    double dx = nx - bx[b] * drift;
                    double dy = ny - by[b] * drift;
                    double rad = br[b] * grow * (1.0 - 0.12 * t);
                    double s = rad - std::sqrt(dx * dx + dy * dy);
                    if (s > bestSdf) bestSdf = s;
                }

                double edgeNoise = (fbm(nx * 3.0 + 4.2 + t * 0.5, ny * 3.0 + 4.2 - t * 0.3, 701u, 4) - 0.5) * 0.16;
                double carve = fbm(nx * 4.2 + 11.0, ny * 4.2 + 11.0, 1933u, 3);
                double field = bestSdf + edgeNoise - holeAmt * (carve * 0.65 + 0.08);

                double alpha = smoothstep(-0.03, 0.05, field)
                             * (1.0 - smoothstep(0.76, 1.0, t))
                             * smoothstep(0.96, 0.84, r);
                double shade = clamp01(0.84 + 0.16 * (-ny * 0.55 - nx * 0.35 + smoothstep(0.0, 0.20, field)));
                uint8_t c = static_cast<uint8_t>(std::round(shade * 255.0));

                int px = gx * cell + cx;
                int py = gy * cell + cy;
                size_t idx = (static_cast<size_t>(py) * N + px) * 4;
                rgba[idx + 0] = c;
                rgba[idx + 1] = static_cast<uint8_t>(std::min(255, static_cast<int>(c) + 8));
                rgba[idx + 2] = 255;
                rgba[idx + 3] = static_cast<uint8_t>(std::round(clamp01(alpha) * 255.0));
            }
        }
    }
    return rgba;
}

// Glossy tapered stylized water droplet streak (aligned vertically for VelocityParallel)
std::vector<uint8_t> buildWaterDroplet(int N) {
    std::vector<uint8_t> rgba(static_cast<size_t>(N) * N * 4, 0);
    double half = (N - 1) * 0.5;
    for (int py = 0; py < N; ++py) {
        double ny = (py - half) / half; // -1 = top tip, +1 = bottom tail
        for (int px = 0; px < N; ++px) {
            double nx = (px - half) / half;
            // Classic cartoon teardrop profile: plump head near y=-0.25, sharp trailing tail toward y=+0.88
            double yNorm = (ny + 0.85) / 1.70; // 0 at leading nose, 1 at tail
            double alpha = 0.0;
            double lum = 1.0;
            if (yNorm > 0.0 && yNorm < 1.0) {
                double halfWidth = 0.26 * std::sin(std::pow(yNorm, 0.58) * PI) * std::pow(1.0 - yNorm, 0.28);
                double d = std::abs(nx) / std::max(0.001, halfWidth);
                alpha = 1.0 - smoothstep(0.72, 1.0, d);
                // Specular inner rim glow for juicy anime water feel
                double spec = std::exp(-std::pow((nx + halfWidth * 0.28) / std::max(0.02, halfWidth * 0.35), 2.0))
                            * std::exp(-std::pow((yNorm - 0.26) / 0.18, 2.0));
                lum = clamp01(0.86 + 0.14 * spec);
            }
            size_t idx = (static_cast<size_t>(py) * N + px) * 4;
            uint8_t c = static_cast<uint8_t>(std::round(lum * 255.0));
            rgba[idx + 0] = c;
            rgba[idx + 1] = static_cast<uint8_t>(std::min(255, static_cast<int>(c) + 6));
            rgba[idx + 2] = 255;
            rgba[idx + 3] = static_cast<uint8_t>(std::round(clamp01(alpha) * 255.0));
        }
    }
    return rgba;
}

} // namespace

int main() {
    constexpr int SIZE = 1024;

    // 1. Silky Polar Coordinates concentric wake/ripple ring
    auto wakeRing = buildPolarRing(
        SIZE,
        {
            {0.74, 0.048, 0.016, 2.0, 0.4, 5.0, 1.1, 1.00},
            {0.67, 0.026, 0.020, 3.0, 2.1, 7.0, 0.3, 0.72},
            {0.81, 0.022, 0.014, 4.0, 4.0, 6.0, 2.5, 0.60},
            {0.58, 0.014, 0.018, 2.0, 5.2, 9.0, 1.7, 0.35},
        },
        48, 0.026, 0.22, 0.0, 0.08, 0.74
    );
    saveRGBA_PNG("water_ring_polar.png", SIZE, SIZE, wakeRing);

    // 2. High-energy Polar Coordinates water splash impact ring with feathered radial streaks
    auto splashBurst = buildPolarRing(
        SIZE,
        {
            {0.62, 0.070, 0.026, 3.0, 0.9, 7.0, 0.4, 1.00},
            {0.73, 0.040, 0.024, 5.0, 2.7, 11.0, 1.8, 0.78},
            {0.51, 0.024, 0.020, 4.0, 4.4, 9.0, 0.2, 0.55},
        },
        36, 0.036, 0.16, 0.85, 0.10, 0.80
    );
    saveRGBA_PNG("water_splash_burst_polar.png", SIZE, SIZE, splashBurst);

    // 3. 4x4 Stylized Cartoon Foam Crown Flipbook
    auto foamSheet = buildFoamFlipbook4x4(SIZE);
    saveRGBA_PNG("water_foam_crown_4x4.png", SIZE, SIZE, foamSheet);

    // 4. Glossy Tapered Water Droplet Streak
    auto droplet = buildWaterDroplet(SIZE);
    saveRGBA_PNG("water_droplet_teardrop.png", SIZE, SIZE, droplet);

    std::cout << "Generated 4 custom 1024x1024 Polar Coordinates water VFX PNGs!\n";
    return 0;
}
