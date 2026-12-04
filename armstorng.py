# num = int(input("Enter a number: "))
# temp = num
# power = len(str(num))
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** power
#     temp //= 10

# if total == num:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")




# for num in range(1, 1001):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         print(num)



# num = 153
# temp = num
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** 3
#     temp //= 10

# if total == num:
#     print("153 is Armstrong")
# else:
#     print("153 is not Armstrong")



# num = int(input("Enter 3 digit number: "))
# temp = num
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** 3
#     temp //= 10

# if total == num:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")



# num = int(input("Enter number: "))
# count = 0

# while num > 0:
#     count += 1
#     num //= 10

# print("Total digits:", count)




# for num in range(1, 5001):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         print(num)



# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))

# for num in range(start, end + 1):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         print(num)



# sum1 = 0
# for num in range(1, 1001):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         sum1 += num

# print("Sum:", sum1)



# count = 0

# for num in range(1, 10001):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         count += 1

# print("Total Armstrong numbers:", count)


# start = int(input("Enter start: "))
# end = int(input("Enter end: "))

# largest = None

# for num in range(start, end + 1):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         largest = num

# if largest is not None:
#     print("Largest:", largest)
# else:
#     print("No Armstrong number found")



# num = int(input("Enter number: "))
# temp = num
# power = len(str(num))
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** power
#     temp //= 10

# if total == num:
#     print("Armstrong")
# else:
#     print("Not Armstrong")



# num = int(input("Enter number: "))
# power = len(str(num))
# total = 0

# for digit in str(num):
#     total += int(digit) ** power

# if total == num:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")





# def is_armstrong(num):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         return True
#     else:
#         return False

# n = int(input("Enter number: "))

# if is_armstrong(n):
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")



# def is_armstrong(num):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     return total == num

# for i in range(1, 10001):
#     if is_armstrong(i):
#         print(i)


# num = int(input("Enter number: "))
# n = num + 1

# while True:
#     temp = n
#     power = len(str(n))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == n:
#         print("Smallest Armstrong:", n)
#         break

#     n += 1




# for num in range(1000, 10000):
#     temp = num
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** 4
#         temp //= 10

#     if total == num:
#         print(num)



# num = int(input("Enter number: "))
# temp = num
# power = len(str(num))
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** power
#     temp //= 10

# if total == num:
#     sum1 = 0
#     temp = num

#     while temp > 0:
#         digit = temp % 10
#         sum1 += digit
#         temp //= 10

#     print("Armstrong Number")
#     print("Sum of digits:", sum1)
# else:
#     print("Not Armstrong Number")



# num = int(input("Enter number: "))
# temp = num
# count = 0

# while temp > 0:
#     count += 1
#     temp //= 10

# temp = num
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** count
#     temp //= 10

# if total == num:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")



# numbers = []

# for num in range(1, 100001):
#     temp = num
#     power = len(str(num))
#     total = 0

#     while temp > 0:
#         digit = temp % 10
#         total += digit ** power
#         temp //= 10

#     if total == num:
#         numbers.append(num)

# numbers.sort()

# if len(numbers) >= 2:
#     print("Second Largest:", numbers[-2])
# else:
#     print("Not found")



start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

armstrong = []

for num in range(start, end + 1):
    temp = num
    power = len(str(num))
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10

    if total == num:
        armstrong.append(num)

print("Armstrong Numbers:", armstrong)