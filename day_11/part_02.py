def count_paths_dp(graph):
    memo = {}

    FFT_BIT = 1
    DAC_BIT = 2
    ALL_BITS = FFT_BIT | DAC_BIT

    def dfs(node, flags):
        if (node, flags) in memo:
            return memo[(node, flags)]

        if node == "fft":
            flags |= FFT_BIT
        elif node == "dac":
            flags |= DAC_BIT

        if node == "out":
            return 1 if flags == ALL_BITS else 0

        total = 0
        for nxt in graph.get(node, []):
            total += dfs(nxt, flags)

        memo[(node, flags)] = total
        return total

    return dfs("svr", 0)


def main():
    graph = {}

    with open("input.txt") as file:
        for line in file:
            line = line.strip().split()
            node = line[0][:-1]
            children = line[1:]
            graph[node] = children

    total_paths = count_paths_dp(graph)
    print("Percorsi validi da svr a out (con dac e fft):", total_paths)


if __name__ == "__main__":
    from time import time
    t0 = time()
    main()
    print("Tempo:", time() - t0)
