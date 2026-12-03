import time

def main():
    with open("input.txt") as file:
        file = [ [int(data.split("-")[0]), int(data.split("-")[1])] for data in file.read().split(",")]

    count = 0
    for start, stop in file:
        for i in range(start, stop+1):
            cut = len(str(i))
            string = str(i)
            if cut % 2 == 0 and string[:cut//2] == string[cut//2:]:
                count += i
    print(count)
                    

if __name__ == "__main__":
    t0 = time.time()
    main()