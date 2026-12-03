from time import time

def main():
    count = 0
    ranges = []
    with open("input.txt", "r") as file:
        for line in file:
            string = line.strip()
            stringisrange = string.count("-")
            if stringisrange == 1:
                area = string.split("-")
                start = int(area[0])
                stop = int(area[1])
                ranges.append((start, stop))
            elif string == "":
                ranges.sort(key=lambda x: x[0])
                i = 0
                while i != len(ranges)-1:
                    start, stop = ranges[i]
                    nextStart, nextStop = ranges[i+1]
                    if nextStart <= stop:
                        ranges[i] = (start, max(stop, nextStop))
                        ranges.pop(i+1)
                    else:
                        i += 1
            elif stringisrange == 0 and string != "":
                ingredient = int(string)
                for start, stop in ranges:
                    if start <= ingredient <= stop:
                        count += 1
                        break
    print(count)

def main_lento():
    count = 0
    ranges = []
    with open("input.txt", "r") as file:
        for line in file:
            string = line.strip()
            stringisrange = string.count("-")
            if stringisrange == 1:
                area = string.split("-")
                start = int(area[0])
                stop = int(area[1])
                ranges.append((start, stop))
            elif stringisrange == 0 and string != "":
                ingredient = int(string)
                for start, stop in ranges:
                    if start <= ingredient <= stop:
                        count += 1
                        break
    print(count)

if __name__ == "__main__":
    t0 = time()
    main()
    t1 = time()
    print(t1-t0)

    t0 = time()
    main_lento()
    t1 = time()
    print(t1-t0)
    