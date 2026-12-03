

def main():
    file = open("input.txt", "r").read().split("\n")
    cursor = 50
    count = 0
    for line in file:
        direction, num = line[0], int(line[1:])
        if direction == "L":
            num = num * -1
        cursor = (cursor + num) % 100
        if cursor == 0:
            count += 1
    print(count)


if __name__ == "__main__":
    main()