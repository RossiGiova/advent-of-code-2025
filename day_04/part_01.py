import time

def main():
    count = 0
    checkarea = [(-1,-1), (0,-1), (1,-1), (1,0), (1,1), (0,1), (-1,1), (-1,0)]
    with open("input.txt") as file:
        lines = [line.strip() for line in file]
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            paperAround = 0
            if char == "@":
                for pos in checkarea:
                    if 0 <= y+pos[0] < len(lines) and 0 <= x+pos[1] < len(line):
                        if lines[y+pos[0]][x+pos[1]] == "@":
                            paperAround += 1
            if paperAround < 4 and char == "@":
                count += 1
    print(count)

if __name__ == "__main__":
    t0 = time.time()
    main()
    t1 = time.time()
    print(t1 -t0)