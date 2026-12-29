def last_n_items(items, n):
    """Return the last n items of a list."""
    result = []
    for i in range(len(items) - n + 1, len(items)):
        result.append(items[i])
    return result


def main():
    data = [10, 20, 30, 40, 50]
    print(last_n_items(data, 2))
    print(last_n_items(data, 5))
    print(last_n_items(data, 0))


if __name__ == "__main__":
    main()
