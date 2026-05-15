def all_subsets(subset: set, set_numbers: set, len_subset: int) -> list:
    '''
    Function, calculating all possible subsets using recursion.
    :param len_subset: required length of subset
    :param subset: current subset
    :param set_numbers: all possible numbers
    :return: list of all possible subsets
    '''
    if len(subset) == k:
        return [subset.copy()]

    set_numbers_test = set_numbers.copy()
    list_final = []

    for num in set_numbers:
        subset.add(num)
        set_numbers_test.remove(num)
        list_final += all_subsets(subset.copy(), set_numbers_test, k)
        subset.remove(num)

    return list_final


if __name__ == '__main__':
    set_numbers = set(map(int, input().split()))
    k = int(input())

    print(all_subsets(set(), set_numbers, k))
