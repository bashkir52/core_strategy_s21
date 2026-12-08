def insertion(a):
    for i in range(len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j] > x:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = x
    return a

a = []
line = input().split()
for x in line:
    number = int(x)
    a.append(number)
print(insertion(a))