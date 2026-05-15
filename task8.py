def all_subsets(subset: set, set_numbers: set) -> list:
    '''
    Function, calculating all possible subsets using recursion.
    :param subset: current subset
    :param set_numbers: all possible numbers
    :return: list of all possible subsets
    '''
    if len(set_numbers) == 0:
        return []

    set_numbers_test = set_numbers.copy()
    list_final = []
    if len(subset) == 0:
        list_final.append({})

    for num in set_numbers:
        subset.add(num)
        set_numbers_test.remove(num)
        list_final += [subset.copy()] + all_subsets(subset.copy(), set_numbers_test)
        subset.remove(num)

    return list_final


if __name__ == '__main__':
    set_numbers = set(map(int, input().split()))

    print(all_subsets(set(), set_numbers))
