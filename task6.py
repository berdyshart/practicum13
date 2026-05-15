'Code, printing all solutions for ABC * 3 = DEF equation.'

for number in range(102, 334):
    result = number * 3
    number_set, result_set = set(str(number)), set(str(result))

    if len(result_set) == 3 and len(number_set) == 3 and\
            number_set & result_set == set():
        print(f'{number}+{number}+{number}={result}')
