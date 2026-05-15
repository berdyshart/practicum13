'Code, checking whether a given number is in a given set of numbers.'

nums = set(map(int, input().split()))
num = int(input())

if num in nums:
    print('Принадлежит.')
else:
    print('Не принадлежит.')
