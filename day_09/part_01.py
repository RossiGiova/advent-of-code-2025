from time import time

def main():
    with open("input.txt") as file:
        coords = [tuple(map(int, i.strip().split(","))) for i in file.readlines()]
    area = 0
    for i in range(len(coords)):
        for j in range(i+1, len(coords)):
            rettangolo = abs(coords[i][0] - coords[j][0] +1) * abs(coords[i][1] - coords[j][1] +1)
            if area < rettangolo:
                area = rettangolo
    print(area)
if __name__ == "__main__":
    t0 = time()
    main()
    print(time()-t0)