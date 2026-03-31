num= 0

for num in range(10):
    print(num)

# Even Numbers
for num in range(20):
    if num % 2 == 0:
        print(num)


#Python words Looping
ejo = "Python"
for num in ejo:
    print(num)

    # Print 10 to One
renum= 10
for i in range(renum, 0, -1):
    print(i)

#  Total of 1 to 100
newsum = 0
for i in range(1, 10):
    newsum = newsum + i
print(newsum)

# Multiplication of 5
# newnum = 5
for i in range(1, 60):
    if i % 5 == 0:
        print(i)


num= 5
for i in range(1, 12):
   print( num * i)

# Divisible By 3
num= 3
array = []
for i in range(1, 50):
    if i % num:
        array.append(i)
print(array)
arrcount = array.count(i)
print(arrcount)

# Largest Numbers
# numarray = [3, 7, 2, 9, 5]
# for i in numarray:
#     if i > numarray[i]:
#         print(i)
#         break
# Largest Numbers
numarray = [3, 7, 2, 9, 5]
looper =numarray[0]
for i in numarray:
    if i > looper:
        looper = i
print("Largest Number",looper)

# Star 5
for i in range(5):
    print("*")