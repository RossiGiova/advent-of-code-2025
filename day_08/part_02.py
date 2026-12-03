from time import time

def main():
    with open("input.txt") as file:
        boxes = [tuple(map(int, line.strip().split(","))) for line in file]

    boxesDistance = []
    for i, (x1, y1, z1) in enumerate(boxes):
        for j in range(i+1, len(boxes)):
            x2, y2, z2 = boxes[j]
            distanza = (x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2
            boxesDistance.append((distanza, boxes[i], boxes[j]))

    boxesDistance.sort(key=lambda x: x[0])

    circuits = [{box} for box in boxes]

    for _, box1, box2 in boxesDistance:
        c1 = c2 = None
        for c in circuits:
            if box1 in c:
                c1 = c
            if box2 in c:
                c2 = c
            if c1 and c2:
                break

        if c1 is c2:
            continue

        new_circuit = c1 | c2
        circuits.remove(c1)
        circuits.remove(c2)
        circuits.append(new_circuit)

        if len(circuits) == 1:
            last_pair = (box1, box2)
            break

    x_product = last_pair[0][0] * last_pair[1][0]
    print("Ultima coppia:", last_pair)
    print("Prodotto delle X:", x_product)

if __name__ == "__main__":
    t0 = time()
    main()
    print("Tempo:", time() - t0)
