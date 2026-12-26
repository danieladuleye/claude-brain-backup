# First guess at prices and pacing for the two boxing design docs (gdd/).
# Everything is priced in FIGHTS (how many fight nights it takes to afford),
# then turned into cash, so the pace stays the same when numbers get changed.
# Run: python3 boxing_economy_sim.py

def nice(n):
    # round to something that looks good on a sign
    if n < 10:
        return max(1, round(n))
    p = 10 ** (len(str(int(n))) - 2)
    return int(round(n / p) * p)

def money(n):
    for size, letter in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= size:
            return f"${n / size:.3g}{letter}"
    return f"${n:.0f}"

SHOW = 1.25      # average crowd bonus: 1.0 for a boring fight, 2.0 for a great one
FILL = 0.85      # average share of seats that sell
SNACKS = 1.20    # snack stand and shirts on top of tickets

# name, seats at the start, seats at the end, ticket, seconds per fight night,
# cost of each buy in fights, cost of moving to the next place in fights
V1 = [
    ("Backyard",      8,    40,    2, 110, [0.4, 0.5, 0.6, 0.7, 0.8, 0.9], 1.6),
    ("Garage",       50,   250,    5, 170, [0.8, 1, 1, 1.2, 1.4, 1.6, 1.8, 2], 4),
    ("Fight club",  300,  1200,   12, 200, [2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5], 14),
    ("Theater",    1500,  6000,   30, 215, [5, 6, 7, 8, 9, 10, 11, 12, 13, 14], 35),
    ("Arena",      8000, 20000,   75, 230, [12, 14, 16, 18, 20, 22, 24, 26, 28, 30], 80),
    ("Stadium",   25000, 80000,  150, 240, [30, 34, 38, 42, 46, 50, 54, 58, 62, 66], 0),
]

# share of the gate your own signed fighters add as the warm up card
UNDERCARD = [0.0, 0.10, 0.20, 0.30, 0.35, 0.40]

# version 2: fighters on the card instead of you. (place, card spots, purse for one
# fighter at the start and end of the place, seconds between cards, costs in cards, move)
V2 = [
    ("Backyard gym",  1, 25,     60, 100, [0.5, 0.6, 0.8, 1, 1.2, 1.4], 2),
    ("Garage gym",    2, 90,    350, 150, [1, 1.2, 1.4, 1.6, 1.8, 2, 2.2, 2.4], 5),
    ("City gym",      3, 500,  2200, 180, [2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7], 16),
    ("Boxing school", 4, 3000, 13000, 200, [6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 40),
    ("Title gym",     5, 18000, 70000, 210, [14, 16, 18, 20, 22, 24, 26, 28, 30, 32], 90),
    ("World camp",    6, 90000, 400000, 220, [34, 38, 42, 46, 50, 54, 58, 62, 66, 70], 0),
]

def walk(rows, gate_at, boost=1.0):
    clock = 0.0
    fights = 0.0
    out = []
    for i, row in enumerate(rows):
        name, secs, costs, move = row[0], row[-3], row[-2], row[-1]
        t0 = clock
        prices = []
        for k, c in enumerate(costs):
            gate = gate_at(i, k / len(costs))
            prices.append(nice(c * gate))
            need = prices[-1] / (gate * boost)
            fights += need
            clock += need * secs
        last = gate_at(i, 1.0)
        mv = nice(move * last) if move else 0
        need = mv / (last * boost)
        fights += need
        clock += need * secs
        out.append((name, t0, clock, gate_at(i, 0), last, prices, mv, fights))
    return out

def gate1(i, done):
    _, a, b, ticket, *_ = V1[i]
    seats = a + (b - a) * done
    return seats * FILL * ticket * SHOW * SNACKS * (1 + UNDERCARD[i])

def gate2(i, done):
    _, spots, a, b, *_ = V2[i]
    return spots * (a + (b - a) * done) * SHOW

def show(title, table):
    print("\n" + title)
    for n, t0, t1, g0, g1, prices, mv, fights in table:
        print(f"{n:14} starts {t0/60:7.0f} min, ends {t1/60:7.0f} min | one night {money(g0)} to {money(g1)} | "
              f"buys {', '.join(money(p) for p in prices)} | move {money(mv)} | fights so far {fights:.0f}")

if __name__ == "__main__":
    a, b = walk(V1, gate1), walk(V2, gate2)
    show("VERSION 1, free player", a)
    show("VERSION 1, 2x tickets", walk(V1, gate1, 2))
    show("VERSION 2, free player", b)
    for label, t in (("v1", a), ("v2", b)):
        day = 25 * 60
        print(label, "days at 25 min a day:", ", ".join(f"{r[0]} day {int(r[1] // day) + 1}" for r in t))
