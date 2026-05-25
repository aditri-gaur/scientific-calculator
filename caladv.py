def calculator():
    import math
    import numpy as np

    history = []
    last_calculation = None

    while True:
        print("""
================= WELCOME TO CALCULATOR =================

This calculator includes:

---------------- BASIC OPERATIONS ----------------
1.  Addition
2.  Subtraction
3.  Multiplication
4.  Division
5.  Integer Division
6.  Remainder
7.  Power
8.  Percentage

---------------- TRIGONOMETRY ----------------
9.  Sine
10. Cosine
11. Tangent
12. Inverse Sine
13. Inverse Cosine
14. Inverse Tangent
15. Degrees to Radians
16. Radians to Degrees

---------------- LOGARITHMIC & EXPONENTIAL ----------------
17. Logarithm
18. Natural Logarithm
19. Exponential
20. Square Root

---------------- SPECIAL FUNCTIONS ----------------
21. Factorial
22. Pi
23. Euler's Number (e)

---------------- MEMORY FUNCTIONS ----------------
24. Memory Store (MS)
25. Memory Recall (MR)
26. Memory Clear (MC)
27. Memory Add (M+)
28. Memory Subtract (M-)

---------------- NUMBER SYSTEM CONVERSIONS ----------------
29. Decimal to Binary
30. Binary to Decimal
31. Decimal to Octal
32. Octal to Decimal
33. Decimal to Hexadecimal
34. Hexadecimal to Decimal

---------------- EQUATION SOLVERS ----------------
35. Quadratic Equation Solver
36. Linear Equation Solver
37. System of Equations Solver

---------------- EXTRA FEATURES ----------------
38. Calculation History
39. Clear History
40. Retry Last Calculation
41. Show Memory Value

---------------- EXIT ----------------
42. Exit

==========================================================
""")

        choice = int(input("Choose an option (1-42): "))

        if choice == 1:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            result = num1 + num2
            print("result:", result)
            history.append(f"Addition: {num1} + {num2} = {result}")
            last_calculation = (choice, (num1, num2), result)

        elif choice == 2:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            result = num1 - num2
            print("result:", result)
            history.append(f"Subtraction: {num1} - {num2} = {result}")
            last_calculation = (choice, (num1, num2), result)

        elif choice == 3:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            result = num1 * num2
            print("result:", result)
            history.append(f"Multiplication: {num1} * {num2} = {result}")
            last_calculation = (choice, (num1, num2), result)

        elif choice == 4:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            if num2 != 0:
                result = num1 / num2
                print("result:", result)
                history.append(f"Division: {num1} / {num2} = {result}")
                last_calculation = (choice, (num1, num2), result)
            else:
                print("Error: Division by zero is not allowed.")

        elif choice == 5:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            if num2 != 0:
                result = num1 // num2
                print("result:", result)
                history.append(f"Integer Division: {num1} // {num2} = {result}")
                last_calculation = (choice, (num1, num2), result)
            else:
                print("Error: Division by zero is not allowed.")

        elif choice == 6:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            if num2 != 0:
                result = num1 % num2
                print("result:", result)
                history.append(f"Remainder: {num1} % {num2} = {result}")
                last_calculation = (choice, (num1, num2), result)
            else:
                print("Error: Division by zero is not allowed.")

        elif choice == 7:
            num1 = float(input("Enter the base number: "))
            num2 = float(input("Enter the exponent: "))
            result = num1 ** num2
            print("result:", result)
            history.append(f"Power: {num1} ** {num2} = {result}")
            last_calculation = (choice, (num1, num2), result)

        elif choice == 8:
            num1 = float(input("Enter the number: "))
            num2 = float(input("Enter the percentage: "))
            result = (num1 * num2) / 100
            print("result:", result)
            history.append(f"Percentage: {num1} * {num2}% = {result}")
            last_calculation = (choice, (num1, num2), result)

        elif choice == 9:
            num = float(input("Enter the angle in degrees: "))
            result = math.sin(math.radians(num))
            print("result:", result)
            history.append(f"Sine: sin({num}°) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 10:
            num = float(input("Enter the angle in degrees: "))
            result = math.cos(math.radians(num))
            print("result:", result)
            history.append(f"Cosine: cos({num}°) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 11:
            num = float(input("Enter the angle in degrees: "))
            result = math.tan(math.radians(num))
            print("result:", result)
            history.append(f"Tangent: tan({num}°) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 12:
            num = float(input("Enter the value: "))
            result = math.degrees(math.asin(num))
            print("result:", result)
            history.append(f"Inverse Sine: asin({num}) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 13:
            num = float(input("Enter the value: "))
            result = math.degrees(math.acos(num))
            print("result:", result)
            history.append(f"Inverse Cosine: acos({num}) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 14:
            num = float(input("Enter the value: "))
            result = math.degrees(math.atan(num))
            print("result:", result)
            history.append(f"Inverse Tangent: atan({num}) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 15:
            num = float(input("Enter the angle in degrees: "))
            result = math.radians(num)
            print("result:", result)
            history.append(f"Degrees to Radians: {num}° = {result} rad")
            last_calculation = (choice, (num,), result)

        elif choice == 16:
            num = float(input("Enter the angle in radians: "))
            result = math.degrees(num)
            print("result:", result)
            history.append(f"Radians to Degrees: {num} rad = {result}°")
            last_calculation = (choice, (num,), result)

        elif choice == 17:
            num = float(input("Enter the number: "))
            base = float(input("Enter the base (default is 10): ") or 10)
            result = math.log(num, base)
            print("result:", result)
            history.append(f"Logarithm: log({num}, base={base}) = {result}")
            last_calculation = (choice, (num, base), result)

        elif choice == 18:
            num = float(input("Enter the number: "))
            result = math.log(num)
            print("result:", result)
            history.append(f"Natural Logarithm: ln({num}) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 19:
            num = float(input("Enter the exponent: "))
            result = math.exp(num)
            print("result:", result)
            history.append(f"Exponential: exp({num}) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 20:
            num = float(input("Enter the number: "))
            result = math.sqrt(num)
            print("result:", result)
            history.append(f"Square Root: sqrt({num}) = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 21:
            num = int(input("Enter the number: "))
            result = math.factorial(num)
            print("result:", result)
            history.append(f"Factorial: {num}! = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 22:
            result = math.pi
            print("result:", result)
            history.append(f"Pi = {result}")
            last_calculation = (choice, (), result)

        elif choice == 23:
            result = math.e
            print("result:", result)
            history.append(f"Euler's number (e) = {result}")
            last_calculation = (choice, (), result)

        elif choice == 24:
            memory = float(input("Enter the number to store in memory: "))
            print("Memory stored:", memory)

        elif choice == 25:
            try:
                print("Memory recall:", memory)
            except:
                print("No value stored in memory.")

        elif choice == 26:
            memory = 0
            print("Memory cleared.")

        elif choice == 27:
            try:
                num = float(input("Enter the number to add to memory: "))
                memory += num
                print("Memory updated:", memory)
            except:
                print("No value stored in memory.")

        elif choice == 28:
            try:
                num = float(input("Enter the number to subtract from memory: "))
                memory -= num
                print("Memory updated:", memory)
            except:
                print("No value stored in memory.")

        elif choice == 29:
            print(f"memory: {memory}")

        elif choice == 30:
            num = int(input("Enter the decimal number: "))
            result = bin(num)
            print("result:", result)
            history.append(f"Decimal to Binary: {num} = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 31:
            num = input("Enter the binary number: ")
            result = int(num, 2)
            print("result:", result)
            history.append(f"Binary to Decimal: {num} = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 32:
            num = int(input("Enter the decimal number: "))
            result = oct(num)
            print("result:", result)
            history.append(f"Decimal to Octal: {num} = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 33:
            num = input("Enter the octal number: ")
            result = int(num, 8)
            print("result:", result)
            history.append(f"Octal to Decimal: {num} = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 34:
            num = int(input("Enter the decimal number: "))
            result = hex(num)
            print("result:", result)
            history.append(f"Decimal to Hexadecimal: {num} = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 35:
            num = input("Enter the hexadecimal number: ")
            result = int(num, 16)
            print("result:", result)
            history.append(f"Hexadecimal to Decimal: {num} = {result}")
            last_calculation = (choice, (num,), result)

        elif choice == 36:
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))
            c = float(input("Enter coefficient c: "))

            discriminant = b**2 - 4*a*c

            if discriminant > 0:
                root1 = (-b + math.sqrt(discriminant)) / (2*a)
                root2 = (-b - math.sqrt(discriminant)) / (2*a)

                print("Roots are real and different:")
                print("Root 1:", root1)
                print("Root 2:", root2)

                history.append(f"Quadratic Solver: Roots = {root1}, {root2}")
                last_calculation = (choice, (a, b, c), (root1, root2))

            elif discriminant == 0:
                root = -b / (2*a)

                print("Roots are real and equal:")
                print("Root:", root)

                history.append(f"Quadratic Solver: Root = {root}")
                last_calculation = (choice, (a, b, c), root)

            else:
                real_part = -b / (2*a)
                imaginary_part = math.sqrt(-discriminant) / (2*a)

                print("Roots are complex:")
                print("Root 1:", complex(real_part, imaginary_part))
                print("Root 2:", complex(real_part, -imaginary_part))

                history.append("Quadratic Solver: Complex Roots")
                last_calculation = (choice, (a, b, c), "Complex Roots")

        elif choice == 36:
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))

            if a != 0:
                result = -b / a
                print("result:", result)

                history.append(f"Linear Solver: result = {result}")
                last_calculation = (choice, (a, b), result)

            else:
                print("Error: Coefficient a cannot be zero.")

        elif choice == 37:
            num_equations = int(input("Enter the number of equations: "))

            coefficients = []
            constants = []

            for i in range(num_equations):
                print("\nEquation", i + 1)

                row = []

                for j in range(num_equations):
                    value = float(input(f"Enter coefficient {j + 1}: "))
                    row.append(value)

                coefficients.append(row)

                constant = float(input("Enter constant value: "))
                constants.append(constant)

            coefficients = np.array(coefficients)
            constants = np.array(constants)

            try:
                solution = np.linalg.solve(coefficients, constants)

                print("\nSolution:")

                for i in range(len(solution)):
                    print("Variable", i + 1, "=", solution[i])

                history.append(f"System Solver: Solution = {solution}")
                last_calculation = (choice, (coefficients, constants), solution)

            except np.linalg.LinAlgError:
                print("Error: No unique solution exists.")

        elif choice == 38:
            print("\nCalculation History:")

            if history:
                for record in history:
                    print(record)
            else:
                print("No calculations yet.")

        elif choice == 39:
            history.clear()
            print("Calculation history cleared.")

        elif choice == 40:
            if last_calculation:
                print("Retrying last calculation...")
                print("Last result:", last_calculation[2])
            else:
                print("No previous calculation to retry.")
        elif choice == 41:
            print(f"memory: {memory}")

        elif choice == 42:
            print("exiting the calculator. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a valid option (1-42).")


calculator()