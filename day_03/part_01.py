from collections import defaultdict
from time import time
from collections import deque

def max_two_digit_queue():
    res = 0
    with open("input.txt") as file:
        for s in file:
            q = deque()
            best = -1

            for c in reversed(s):
                d = ord(c) - 48

                while q and q[0] < d:
                    q.popleft()
                q.appendleft(d)

                best = max(best, d * 10 + q[-1])
            res += best
        print(res)

def main_rotto():
    with open("input.txt") as file:
        area = [str(i) for i in range(9,-1, -1)]
        for line in file:
            diz = defaultdict(list)
            line = line.replace("\n", "")
            len_line = len(line)
            for pos, num  in enumerate(line):
                diz[num].append(pos)
            sol = set()
            while sol < 2:
                ...

def main_chat():
    res = 0
    with open("input.txt") as file:
        for s in file:
            n = len(s)
            if n < 2:
                raise ValueError("La stringa deve contenere almeno 2 cifre")

            max_right = ord(s[-1]) - 48
            best = -1

            for i in range(n - 2, -1, -1):
                d = ord(s[i]) - 48
                cand = d * 10 + max_right
                if cand > best:
                    best = cand
                    if best == 99:
                        return 99
                if d > max_right:
                    max_right = d

            res += best
        print(res)



def main():
    with open("input.txt") as file:
        result = 0
        for line in file:
            line = line.replace("\n", "")
            sol = ["-1", "-1"]
            len_line = len(line)-1
            for num, char in enumerate(line):
                if sol[0] < char and num < len_line:
                    sol = [line[num], line[num+1]]
                elif sol[1] < char <= sol[0] or (len_line == num and sol[1] < char):
                    sol[1] = char
            result += int(sol[0] + sol[1])
        print(result)

if __name__ == "__main__":
    t0 = time()
    main()
    t1 = time()
    print(t1-t0)

    t0 = time()
    main_chat()
    t1 = time()
    print(t1-t0)

    t0 = time()
    max_two_digit_queue()
    t1 = time()
    print(t1-t0)