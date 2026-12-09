import sys

VARIANT = 23
N = 31 

M_RUNS_0 = {1: 4, 2: 2, 3: 1, 4: 1}
M_RUNS_1 = {1: 4, 2: 2, 3: 1, 5: 1}


def get_m_seq(seed, tap):
    reg = [int(b) for b in f"{seed:05b}"]
    start = list(reg)
    res = []

    while True:
        res.append(reg[-1])
        fb = reg[tap - 1] ^ reg[-1]
        reg = [fb] + reg[:-1]
        if reg == start:
            break
    return res


def count_runs(bits):
    runs = []
    cur_bit = bits[0]
    cur_len = 1

    for b in bits[1:]:
        if b == cur_bit:
            cur_len += 1
        else:
            runs.append([cur_bit, cur_len])
            cur_bit = b
            cur_len = 1
    runs.append([cur_bit, cur_len])

    if len(runs) > 1 and runs[0][0] == runs[-1][0]:
        runs[0][1] += runs[-1][1]
        runs.pop()

    r0, r1 = {}, {}
    for bit, length in runs:
        d = r0 if bit == 0 else r1
        d[length] = d.get(length, 0) + 1
    return r0, r1


def calc_corr(seq1, seq2):
    n = len(seq1)
    res = []
    for shift in range(n):
        same = 0
        for i in range(n):
            if seq1[i] == seq2[(i - shift) % n]:
                same += 1
        diff = n - same
        res.append(same - diff)
    return res


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def print_dict(d):
    return ", ".join(f"{k}: {d[k]}" for k in sorted(d))


def check_seq(bits):
    n = len(bits)
    zeros = bits.count(0)
    ones = n - zeros
    r0, r1 = count_runs(bits)
    acf = calc_corr(bits, bits)

    side_lobes = {}
    for val in acf[1:]:
        side_lobes[val] = side_lobes.get(val, 0) + 1

    ok_bal = "да" if abs(ones - zeros) <= 1 else "нет"
    ok_runs = "да" if (r0 == M_RUNS_0 and r1 == M_RUNS_1) else "нет"
    ok_acf = "да" if (acf[0] == n and all(x == -1 for x in acf[1:])) else "нет"

    print(f"\n({n} бит): {''.join(map(str, bits))}")
    print(f"  1. Баланс: 0 -> {zeros}, 1 -> {ones}, разница = {abs(ones - zeros)} (выполнено: {ok_bal})")
    print(f"  2. Серии: для 0 {{{print_dict(r0)}}}; для 1 {{{print_dict(r1)}}}")
    print(f"     Совпадает с m-последовательностью: {ok_runs}")
    print(f"  3. R(0) = {acf[0]}/{n}, при t != 0: {{{print_dict(side_lobes)}}}")
    print(f"     Свойство R(t != 0) = -1/{n}: {ok_acf}")


def main():
    is_even = len(sys.argv) > 1 and sys.argv[1] == "even"
    if is_even:
        tap_x, tap_y = 3, 3
        fig = "4.4"
    else:
        tap_x, tap_y = 4, 2
        fig = "4.5"


    ref = get_m_seq(30, 2)
    check_seq(ref)

    g_list = []
    seeds = [(VARIANT, VARIANT + 7), (VARIANT + 1, VARIANT + 2)]

    for idx, (sx, sy) in enumerate(seeds, 1):
        x = get_m_seq(sx, tap_x)
        y = get_m_seq(sy, tap_y)
        period = (len(x) * len(y)) // gcd(len(x), len(y))

        print(f"\nG{idx}: x={sx:05b}, y={sy:05b} | периоды: {len(x)} и {len(y)}, общий цикл: {period}")
        block = [x[i % len(x)] ^ y[i % len(y)] for i in range(N)]
        check_seq(block)
        g_list.append(block)




if __name__ == "__main__":
    main()