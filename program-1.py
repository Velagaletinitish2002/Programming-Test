# Program-1.py
# Calculator using Class
# Inputs: a (float), b (float), operation (string)

class Calculator:
    def __init__(self, a, b, operation):
        self.a = a
        self.b = b
        self.operation = operation.lower()   # convert to lowercase for safety

    def calculate(self):
        if self.operation == "add":
            return self.a + self.b
        elif self.operation == "sub":
            return self.a - self.b
        elif self.operation == "mul":
            return self.a * self.b
        elif self.operation == "div":
            if self.b == 0:
                return "Error: Division by zero"
            return self.a / self.b
        else:
            return "Invalid operation"

# -------------------
# Example Execution
# -------------------
if __name__ == "__main__":
    # Take inputs from user
    a = float(input("Enter first number (a): "))
    b = float(input("Enter second number (b): "))
    operation = input("Enter operation (add, sub, mul, div): ")

    # Create calculator object
    calc = Calculator(a, b, operation)

    # Print result
    print("Result:", calc.calculate())
