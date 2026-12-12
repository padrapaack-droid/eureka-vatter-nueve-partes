"""Optional independent bigint/integer spot check of the four-central-rank ray law."""
from random import Random

def ranks(w):
    # Rightmost placement of the last letter into distinct intervals.
    f = [[1]]
    for i, cap in enumerate(w):
        n = len(f[i]) + cap
        diff = [0] * (n + 1)
        diff[0] = 1
        diff[1] = -1
        lower = 1
        for p in range(i, -1, -1):
            maxletter = w[p]
            if maxletter < lower:
                continue
            for j, a in enumerate(f[p]):
                diff[j + lower] += a
                diff[j + maxletter + 1] -= a
            lower = maxletter + 1
        run = 0
        row = []
        for value in diff[:n]:
            run += value
            row.append(run)
        f.append(row)
    return f[-1]

def central(high):
    word = [z for cap in high for z in (cap, 1)][:-1]
    row = ranks(word)
    j = (sum(word) + 1) // 2 + 1
    return tuple(row[i] - row[i-1] for i in range(j, j+4))

def main():
    gen = Random(20261204)
    checked = 0
    for _ in range(1200):
        u = gen.randrange(2, 60)
        d, c, b = sorted(gen.randrange(u+1, 200) for _ in range(3))
        upper = b+c+d-u-10
        if upper < b:
            continue
        a = gen.choice([b, upper, gen.randrange(b, upper+1)])
        high = [u,a,b,c,d]
        gen.shuffle(high)
        move = lambda t: [x if x == u else x+t for x in high]
        base, one = central(high), central(move(1))
        slope = tuple(y-x for x,y in zip(base,one))
        assert all(x>y for x,y in zip(slope,slope[1:])), (high,slope)
        for t in (2,7,100):
            assert central(move(t)) == tuple(x+t*s for x,s in zip(base,slope)), (high,t)
            checked += 1
    print(f"{checked} shifted profiles agree; seed=20261204.")
if __name__ == "__main__":
    main()
