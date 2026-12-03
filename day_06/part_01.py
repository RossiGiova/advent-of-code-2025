from math import prod

def main():
    count = 0
    betterMatrix = []

    with open("input.txt") as file:
        for line in reversed(file.readlines()):
            matrixLine = [val for val in line.strip().split(" ") if val != ""]
            betterMatrix.append(matrixLine)

        for col in range(len(betterMatrix[0])):
            values = [int(betterMatrix[row][col]) for row in range(1, len(betterMatrix))]

            if betterMatrix[0][col] == "*":
                count += prod(values)
            elif betterMatrix[0][col] == "+":
                count += sum(values)

    print(count)

if __name__ == "__main__":
    main()
