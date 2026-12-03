from math import prod

def main():
    count = 0

    with open("input.txt") as file:
        all_lines = file.readlines()
    lines = [line.replace("\n", "") for line in all_lines[:-1]]
    operators = list(all_lines[-1].replace(" ", "").rstrip("\n"))

    i = 0
    nums = []
    for cal in range(len(lines[0])):
        num = ""
        for row in range(len(lines)):
            num += lines[row][cal]
        num = num.strip()
        if num != "":
            nums.append(int(num))
        else:
            if operators[i] == "+":
                count += sum(nums)
            else:
                count += prod(nums)
            i += 1
            nums.clear()
    if nums:
        if operators[i] == "+":
            count += sum(nums)
        else:
            count += prod(nums)
    print(count)

if __name__ == "__main__":
    main()
