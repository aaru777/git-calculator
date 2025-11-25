# ...existing code...
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def main():
    print("Simple Calculator")
    print("Operations: +, -")
    
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -): ")
        num2 = float(input("Enter second number: "))
        
        if operator == '+':
            result = add(num1, num2)
        elif operator == '-':
            result = subtract(num1, num2)
        else:
            print("Invalid operator")
            return
            
        print(f"Result: {result}")
        
    except ValueError:
        print("Please enter valid numbers")

if __name__ == "__main__":
    main()