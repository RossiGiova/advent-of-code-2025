from math import prod
from time import time

def main():
    count = 0
    allShapes = []
    shapeSizes = []
    presentArea = {}
    with open("input.txt") as file:
        data = file.readlines()
        for i in range(len(data)):
            data[i] = data[i].strip()
            if len(data[i]) == 2 and ":" in data[i]:
                shape = []
                size = 0
                for j in range(1,4):
                    partOfShape = data[i+j].strip()
                    size += partOfShape.count("#")
                    shape.append(list(partOfShape))
                allShapes.append(shape)
                i+=3
                shapeSizes.append(size)
            elif "x" in data[i]:
                operatori, numeriStr = data[i].split(":")
                area = (int(operatori.split("x")[0]), int(operatori.split("x")[1]))
                space = prod(area)
                numeri = []
                shapeSpace = 0
                for n, num in enumerate(numeriStr.strip().split(" ")):
                    numeri.append(int(num.strip()))
                    shapeSpace += numeri[n] * shapeSizes[n]
                if shapeSpace < space:
                    presentArea[area] = numeri
        print(len(presentArea.keys()))
              
if __name__ == "__main__":
    t0 = time()
    main()
    print(time() - t0)