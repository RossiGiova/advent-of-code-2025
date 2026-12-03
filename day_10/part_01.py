from itertools import combinations

def main():
    patterns = []
    buttons = []
    count = 0

    with open("short.txt") as file:
        for line in file.readlines():
            line = line.strip().split(" ")
            patterns.append(line[0][1:-1])
            buttons.append([tuple(map(int, b[1:-1].split(","))) for b in line[1:-1]])

    print(patterns)
    print(buttons)

    for j in range(len(patterns)):
        num_el = len(patterns[j])
        target = patterns[j]
        found = False

        for i in range(1, len(buttons[j]) + 1):
            if found:
                break
            for combo in combinations(buttons[j], i):
                state = ["." for _ in range(num_el)]
                for button in combo:
                    for z in button:
                        state[z] = "#" if state[z] == "." else "."
                if "".join(state) == target:
                    count += i
                    found = True
                    break

    print(count)

if __name__ == "__main__":
    main()
