Numbers = []
Even = []
Odd = []
for i in range(1,51):
    Numbers.append(i)
    if i % 2 == 0:
        Even.append(i)
    else:
        Odd.append(i)
print(Numbers)
print(Odd)
print(Even)

