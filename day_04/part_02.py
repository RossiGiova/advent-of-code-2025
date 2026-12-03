import time

def main():
    count = 0
    checkarea = [(-1,-1), (0,-1), (1,-1), (1,0), (1,1), (0,1), (-1,1), (-1,0)]
    with open("input.txt") as file:
        lines = [line.strip() for line in file]
    iCanRemovePaper = True
    while iCanRemovePaper:
        posTakeablePaper = []
        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                paperAround = 0
                if char == "@":
                    for pos in checkarea:
                        searchY = y+pos[0]
                        searchX = x+pos[1]
                        if 0 <= searchY < len(lines) and 0 <= searchX < len(line):
                            if lines[searchY][searchX] == "@":
                                paperAround += 1
                if paperAround < 4 and char == "@":
                    posTakeablePaper.append((y, x))
        if posTakeablePaper == []:
            iCanRemovePaper = False
        else:
            count += len(posTakeablePaper)
            for y, x in posTakeablePaper:
                line = lines[y]
                line = line[:x] + "." + line[x+1:]
                lines[y] = line

    print(count)

if __name__ == "__main__":
    t0 = time.time()
    main()
    t1 = time.time()
    print(t1 -t0)