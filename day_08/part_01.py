from time import time
from math import prod

def main():
    with open("input.txt") as file:
        boxes = [tuple(map(int, line.split(","))) for line in file]

    boxesDistance = []
    for i, (x1, y1, z1) in enumerate(boxes):
        for j in range(i+1, len(boxes)):
            x2, y2, z2 = boxes[j]
            distanza = (x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2
            boxesDistance.append((distanza, boxes[i], boxes[j]))

    boxesDistance.sort(key=lambda x: x[0])
    limite = min(1000, len(boxesDistance))
    top_distances = boxesDistance[:limite]

    boxesGroups = []

    for _, box1, box2 in top_distances:
        found = False
        for group in boxesGroups:
            if box1 in group or box2 in group:
                group.add(box1)
                group.add(box2)
                found = True
                break
        if not found:
            boxesGroups.append({box1, box2})

    merged = True
    while merged:
        merged = False
        new_groups = []
        while boxesGroups:
            current = boxesGroups.pop(0)
            i = 0
            while i < len(boxesGroups):
                if current.intersection(boxesGroups[i]):
                    current.update(boxesGroups.pop(i))
                    merged = True
                else:
                    i += 1
            new_groups.append(current)
        boxesGroups = new_groups

    len_el = []
    for group in boxesGroups:
        len_el.append(len(group))
    len_el.sort(reverse=True)
    print(prod(len_el[0:3]), " ", len_el[0:3])

if __name__ == "__main__":
    t0 = time()
    main()
    print("Tempo:", time() - t0)
