# #  Exception Handling is a mechanism in Python to handle runtime errors gracefully.

# # Instead of your program crashing, you can catch the error and handle it.

# # Common errors include: ZeroDivisionError, ValueError, FileNotFoundError, etc.


# try:
#     number=int(input("enter the number"))
#     print(1/number)
# except ZeroDivisionError:
#     print("you cannot divide by zero")
# except ValueError:
#     print("wrong choice")
# except Exception:
#     print("something went wrong")
# finally:
#     print("do some clean up here")



try:
    num=int(input("enter the number"))
    result=10/num
except ZeroDivisionError:
    print("donot enter 0")
except ValueError:
    print("enter the integer")
except Exception:
    print("something went wrong")
else:
    print(f"The result is{result}")
finally:
    print("execution finished")