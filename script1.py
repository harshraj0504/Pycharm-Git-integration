# def celc_foren(c):
#     f=(9*c)/5
#     f+=32
#     return f;
#
# c=int(input("Enter a celcious "));
# print(celc_foren(c))


# import random
# import string
#
# def password_generator(length):
#     chars = string.ascii_letters + string.digits + string.punctuation
#     password = ''.join(random.choice(chars) for _ in range(length))
# print(password_generator(12))

# def leapyear(year):
#     if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#         return True
#     else:
        # return False

arr = [5, 2, 9, 1, 3]
length = len(arr)

for i in range(length):
    for j in range(i + 1, length):
        if arr[i] > arr[j]:
            arr[i], arr[j] = arr[j], arr[i]

print(arr)

