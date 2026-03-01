print("Введите длину массива, пожалуйста")
a = int(input())
b = []
d = 0
for i in range (a):
    c = int(input())
    b.append(c)
    d+=1
    if (d == 15 or d==a):
        print(b)
        break




