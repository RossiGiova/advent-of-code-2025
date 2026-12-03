from time import time

def main():
    count = 0
    with open("input.txt") as file:
        lines = [list(line.strip()) for line in file]
    for i in range(len(lines[0])):
        if lines[0][i] == "S":
            beamVisited = set()
            thereIsBeam = [(0, i)]
            idx = 0
            while idx < len(thereIsBeam):
                start, x = thereIsBeam[idx]
                idx += 1
                for y in range(start, len(lines)):
                    if (y, x) in beamVisited:
                        break
                    beamVisited.add((y, x))
                    if lines[y][x] == "^":
                        thereIsBeam.append((y, x - 1))
                        thereIsBeam.append((y, x + 1))
                        count += 1
                        break
            break
        break
    print(count)



if __name__ == "__main__":
    t0 = time()
    main()
    t1 = time()
    print(t1-t0)