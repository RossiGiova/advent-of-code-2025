from time import time

def main():
    with open("input.txt") as file:
        lines = [list(line.strip()) for line in file]

    H = len(lines)
    W = len(lines[0])

    for start_col in range(W):
        if lines[0][start_col] == "S":
            break

    timelines = [[0] * W for _ in range(H)]
    timelines[0][start_col] = 1

    for r in range(H - 1):
        for c in range(W):
            n = timelines[r][c]
            if n == 0:
                continue
            if lines[r][c] == "^":
                if c - 1 >= 0:
                    timelines[r + 1][c - 1] += n
                if c + 1 < W:
                    timelines[r + 1][c + 1] += n
            else:
                timelines[r + 1][c] += n

    count = sum(timelines[-1])
    for timeline in timelines:
        print(timeline)
    print(count)

def main_quantum_one_list():
    with open("input.txt") as file:
        lines = [line.strip() for line in file]

    H = len(lines)
    W = len(lines[0])

    for c in range(W):
        if lines[0][c] == "S":
            start_col = c
            break

    current = [0] * W
    current[start_col] = 1

    for r in range(H - 1):
        next_row = [0] * W

        for c in range(W):
            n = current[c]
            if n == 0:
                continue

            if lines[r][c] == "^":
                if c - 1 >= 0:
                    next_row[c - 1] += n
                if c + 1 < W:
                    next_row[c + 1] += n
            else:
                next_row[c] += n

        current = next_row

    print(sum(current))




if __name__ == "__main__":
    t0 = time()
    main()
    print(time()-t0)

    t0 = time()
    main_quantum_one_list()
    print(time()-t0)