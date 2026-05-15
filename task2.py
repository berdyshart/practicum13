'Code, evaluating an amount of courses chosen by students.'

amount_of_students = int(input())
courses = set()

for _ in range(amount_of_students):
    courses.add(input())

print(len(courses))
