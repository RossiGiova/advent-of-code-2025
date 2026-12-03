from time import time

def ric(graph, node):
    if node == "out":
        return 1
    
    total = 0
    for nextNode in graph.get(node, []):
        total += ric(graph, nextNode)
    
    return total


def main():
    graph = {}

    with open("input.txt") as file:
        for line in file:
            line = line.strip().split()
            node = line[0][:-1]
            children = line[1:]
            graph[node] = children

    count = ric(graph, "you")
    print(count)


if __name__ == "__main__":
    t0 = time()
    main()
    print(time()-t0)