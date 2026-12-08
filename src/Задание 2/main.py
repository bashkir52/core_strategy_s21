def selection(a):
    for i in range(len(a)):
        min = i
        for j in range(i+1, len(a)):
            if a[j] < a[min]:
                min = j
        a[i], a[min] = a[min], a[i]
    return a

a = []
line = input().split()
for x in line:
    number = int(x)
    a.append(number)
print(selection(a)) 