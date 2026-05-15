'Code, checking whether number is in an intersection of two sets.'

set1 = {int(num) for num in input().split()}
set2 = {int(num) for num in input().split()}
number = int(input())

print(number in set1 & set2)
