'Code, evaluating products, prefered only by Sladkoegkin.'

preferences_S = set(input().split())
amount_of_friends = int(input())

for _ in range(amount_of_friends):
    preferences_friend = set(input().split())
    preferences_S = preferences_S.difference(preferences_friend)

print(len(preferences_S))
