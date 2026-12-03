import time

def main():
    with open("input.txt", "r") as f:
        lines = [ln for ln in f.read().splitlines() if ln]
    cursor = 50
    count = 0
    for line in lines:
        val = 1
        direction, num = line[0], int(line[1:])
        if direction == "L":
            val = -1
        for _ in range(num):
            cursor = (cursor + val) % 100
            if cursor == 0:
                count += 1
    print(count)

def main2():
    lockValue = 50
    res = 0

    with open("input.txt", "r") as fp:
        for riga in fp:
            riga = riga.strip()
            
            dir = -1 if riga[0] == "L" else 1
            value = int(riga[1:])

            for i in range(value):
                lockValue = (lockValue + dir) % 100
                if lockValue == 0:
                    res += 1
    print(res)

def main():
    moves = open("input.txt").read().splitlines()

    pos = 50
    count = 0

    for line in moves:
        direction = line[0]
        steps = int(line[1:])

        if direction == "L":
            steps = -steps

        start = pos
        end = pos + steps

        if steps > 0:
            crossings = (end // 100) - (start // 100)
        else:
            crossings = (-start // 100) - (-end // 100)

        count += abs(crossings)
        pos = end % 100

    print(count)

def main3():
    with open("input.txt", "r") as f:
        moves = [ln for ln in f.read().splitlines() if ln]

    pos = 50
    count = 0

    for line in moves:
        direction = line[0]
        steps = int(line[1:])

        if direction == "L":
            steps = -steps

        start = pos
        end = pos + steps

        if steps > 0:
            crossings = (end // 100) - (start // 100)
        else:
            crossings = (-start // 100) - (-end // 100)

        count += abs(crossings)
        pos = end % 100

    print(count)

def main4():
    ROTATIONS = list(open("input.txt", "r").read().replace("L", "-").replace("R","").split("\n"))
    dial = 50
    zeros = 0
    for n in ROTATIONS:
        at_zero = dial == 0
        r, dial = divmod(dial + int(n), 100)
        zeros += abs(r)
        if int(n) < 0:
            zeros += (dial == 0) - at_zero
    print(zeros)


if __name__ == "__main__":
    t0 = time.time()
    main()
    t1 = time.time()
    total = t1-t0
    print(total)
    t0 = time.time()
    main2()
    t1 = time.time()
    total = t1-t0
    print(total)
    t0 = time.time()
    main3()
    t1 = time.time()
    total = t1-t0
    print(total)
    t0 = time.time()
    main4()
    t1 = time.time()
    total = t1-t0
    print(total)