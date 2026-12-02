print("========================")
print("PYTHON CALCULATOR")
print("Version5.0")
print("========================")
def add(a,b):
    return a+b
def subtract (a,b):
    return a-b
def multiply (a,b):
    return a*b
def divide (a,b):
    return a/b
while True:
    print("1. Addition = ")
    print("2. Subtraction = ")
    print("3. Multiplication = ")
    print("4. Division = ")
    print("5. Exit : ")     
    choice = input("Enter your choice :")
    if choice == "5":
         print("Thank You!")
         break
    num1=float(input("Enter the first number: "))
    num2=float(input("Enter the second number: "))
    

    if choice == "5":
     print("Thank You!")
     break
    if choice == "1":
         print("Result :", add(num1,num2))
    elif choice == "2": 
        print("Result",subtract( num1,num2))
    elif choice == "3":
        print("Result :" ,multiply (num1,num2))
    elif choice == "4":
        if num2 == 0:
            print("Error : Cannot divide by zero!")
        else:       
             print("Result: ", divide (num1,num2))

    else:
         print("Invalid choice")  
print("========================")