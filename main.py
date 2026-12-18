import argparse

def bubble_sort(a, k):
    swaps = 0
    comparisons = 0
    passes = []

    if k == 0:
        return swaps, comparisons, passes

    n = len(a)

    for i in range(n - 1):
        swapped = False
        pass_comparisons = 0

        for j in range(n - i - 1):
            comparisons += 1
            pass_comparisons += 1

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]

                swaps += 1
                swapped = True

                if swaps == k:
                    passes.append(pass_comparisons)
                    return swaps, comparisons, passes

        passes.append(pass_comparisons)

        if not swapped:
            break

    return swaps, comparisons, passes

def is_sorted(a):
    for i in range(len(a) - 1):
        if a[i] > a[i + 1]:
            return False

    return True

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--values",
        nargs="+",
        type=int,
        required=True
    )

    parser.add_argument(
        "--limit",
        type=int,
        required=True
    )

    parser.add_argument(
        "--report",
        action="store_true"
    )

    args = parser.parse_args()

    if args.limit < 0:
        parser.error("Количество обменов должно быть неотрицательным")

    a = args.values

    swaps, comparisons, passes = bubble_sort(a, args.limit)

    print(*a)
    print(swaps)
    print("YES" if is_sorted(a) else "NO")

    if args.report:
        print(comparisons)

        if passes:
            print(*passes)
        else:
            print("EMPTY")

if __name__ == "__main__":
    main()