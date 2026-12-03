import time

def main():
    with open("input.txt") as file:
        file = [ [int(data.split("-")[0]), int(data.split("-")[1])] for data in file.read().split(",")]

    count = 0
    for start, stop in file:
        for i in range(start, stop):
            string = str(i)
            string_len = len(string)
            string_len_cut = (string_len//2)+1
            for cut in range(1, string_len_cut): 
                if string_len % cut == 0 and len(set(string[j:j+cut] for j in range(0, string_len, cut))) == 1:
                    count += i
                    break
                    
def getRepetitionss(s):
    index = (s+s).find(s, 1, -1)
    return None if index == -1 else int(s[:index])


def part_2(fname):
    res = 0
    with open(fname,"r") as fp:
        ranges = fp.readline().split(",")
        for r in ranges:
            start = int(r.split("-")[0])
            stop = int(r.split("-")[1])
            for val in range(start,stop):
                repetition = getRepetitionss(str(val))
                if repetition != None:
                    res += val

    print(res)

def day2(filepath):
    part1 = 0
    part2_l = set()
    with open(filepath) as inputfile:
        for line in inputfile:
            data = (line.split(","))
    
    for line in data:
        start, end = line.split("-")
        for num in range(int(start), int(end)+1):
            num = str(num)
            if num[:int(len(num)/2)] == num[int(len(num)/2):]:part1+=int(num)
            for segment_l in range(1, len(num)//2+1):
                segments = len(num)//segment_l
                if num[:segment_l] * segments==num:part2_l.add(int(num))
    part2 = sum(part2_l)
    return part1, part2

def aoc02():  
    inv = lambda s, f: any(s == s[:len(s)//k]*k for k in range(2, len(s)+1 if f else 3) if len(s) % k == 0)
    L = [tuple(map(int, r.split("-"))) for r in open("input.txt").read().split(",")]
    print([sum(sum(x for x in range(a, b+1) if inv(str(x), v)) for (a, b) in L) for v in (0, 1)])

if __name__ == "__main__":
    t0 = time.time()
    main()
    t1 = time.time()
    total = t1-t0
    print(total)

    t0 = time.time()
    day2("input.txt")
    t1 = time.time()
    total = t1-t0
    print(total)

    t0 = time.time()
    part_2("input.txt")
    t1 = time.time()
    total = t1-t0
    print(total)
