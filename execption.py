# try:
#     a=10
#     b=0
#     print(a/b)
# except ZeroDivisionError:
#     print("division by zero is not possible")


# try:
#         a=int("hello")
#         print(a)

# except ValueError:
#         print("invalid value")

# finally:
#         print("thank you")


# try:
#     a=[10,20,30,40]
#     print(a[5])
# except IndexError:
#     print("index is not available")
# finally:
#     print("list operation is completed")



# try:
#     a={"name":"neha","age":20}
#     print(a["city"])
# except KeyError:
#     print("key is not available")
# finally:
#     print("dictionary operation is completed")
    


# try:
#     f = open("file.text","r")
#     print(f.read())

# except FileNotFoundError:
#     print("file is not available")

# finally:
#     print("file operation completed")



# try:
#     a=10
#     b="hello"
#     print(a+b)

# except TypeError:
#     print("incompatible types for concatenation")

# finally:
#     print("operation completed")



# try:
#     print(x)

# except NameError:
#     print("variable is not defined")

# finally:
#     print("Thank you")


# try:
#     a=int("abc")
#     b=10/0
#     print(a+b)
# except ValueError:
#     print("invalid value")
# except ZeroDivisionError:
#     print("division by zero is not possible")
# finally:
#     print("operation completed")


# try:
#     a=10
#     a.append(20)
# except AttributeError:
#     print("attribute not found")
# finally:
#     print("operation completed")


try:
    import math
    print(math.exp(10000))
except OverflowError:
    print("result is too large")
finally:
    print("operation completed")
