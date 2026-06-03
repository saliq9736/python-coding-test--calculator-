
def add(a,b):
    return a+b
def subtraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a/b
def main():
    try:
        num1 =float(input("enter firt number:"))
        num2 =float(input("enter second number:"))
        operation =input("enter operation(+,-,*,/):")
        if operation =="+":
            result = add(num1,num2)
        elif operation =="-":
            result= subtraction(num1,num2)
        elif operation =="*":
            result = multiplication(num1,num2)
        elif operation =="/":
            result = division (num1,num2)
        else:
            print("Invalid operation")
            return
        print("Result:",result)
    except ValueError:
        print("error. Please enter valid numeric values.")
if __name__ == "__main__":  
    main()
            