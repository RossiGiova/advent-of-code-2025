from collections import defaultdict

def main_rotto():
    with open("short.txt") as file:
        area = [str(i) for i in range(9,0, -1)]
        cap = 12
        res = 0
        for line in file:
            diz = defaultdict(list)
            line = line.replace("\n", "")
            for pos, num  in enumerate(line):
                diz[num].append(pos)
            sol = []
            for index in area:
                for el in diz[index].reverse():
                    sol.append(el)
                    if len(sol) >= cap:
                        break
                if len(sol) >= cap:
                    break
            sol.sort()
            print(int("".join([line[i] for i in sol])))
            res += int("".join([line[i] for i in sol]))
        print(res)

def main():
    res = 0
    with open("input.txt") as file:
        for line in file:
            line = line.replace("\n", "")
            stack = []
            len_line = len(line)
            cap = 12
            for i, val in enumerate(line):
                while stack and val > stack[-1] and len(stack) - 1 + (len_line - i) >= cap:
                    stack.pop()
                if len(stack) < cap:
                    stack.append(val)
            res += int("".join(stack))

    print(res)

if __name__ == "__main__":
    main()