n = [[1, 2, 3], [4, 5, 6, 7, 8, 9]]


def flatten(lists):
    result = []
    for numbers in lists:
        for number in numbers:
            result.append(number)
    return result


print(flatten(n))

 