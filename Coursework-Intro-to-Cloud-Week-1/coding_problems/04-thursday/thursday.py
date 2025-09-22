def pyramid(n: int) -> list:
    # result = []

    # for i in range(1, n+1):
    #     result.append([1] * i)

    # return result

    return [[1] * i for i in range(1, n+1)]
