
import csv
expression=[]
results=[]
operators=[]
magnitudes=[]
file=open("history.csv","r",newline="")
reader=csv.reader(file)
header=next(reader,None)
for row in reader:
    if len(row)==4:
        expressions.append(row[0])
        results.append(float(row[1]))
        operators.append(row[2])
        magnitudes.append(float(row[3]))

file.close()

running = True

while running:
    print("\n--- Calculation History Logger ---")
    print("1. Perform a calculation")
    print("2. View calculation history")
    print("3. View summary stats")
    print("4. Exit")

    choice = input("Enter choice (1/2/3/4): ").strip()

    if choice == "1":
        num1_text = input("Enter first number: ").strip()
        op = input("Enter operator (+, -, *, /): ").strip()
        num2_text = input("Enter second number: ").strip()

        clean1 = num1_text.lstrip("-")
        clean2 = num2_text.lstrip("-")
        valid_num1 = clean1.replace(".", "", 1).isdigit() and clean1 != "."
        valid_num2 = clean2.replace(".", "", 1).isdigit() and clean2 != "."

        if valid_num1 and valid_num2 and (op == "+" or op == "-" or op == "*" or op == "/"):
            a = float(num1_text)
            b = float(num2_text)

            if op == "/" and b == 0:
                print("Error: Cannot divide by zero.")
            else:
                if op == "+":
                    res = a + b
                elif op == "-":
                    res = a - b
                elif op == "*":
                    res = a * b
                else:
                    res = a / b

                res_rounded = round(res, 4)
                mag = abs(res_rounded)
                expr = num1_text + " " + op + " " + num2_text

                expressions.append(expr)
                results.append(res_rounded)
                operators.append(op)
                magnitudes.append(mag)

                out_file = open("history.csv", mode="a", newline="")
                writer = csv.writer(out_file)
                writer.writerow([expr, res_rounded, op, mag])
                out_file.close()

                print("Result: " + expr + " = " + str(res_rounded) + " (saved)")
        else:
            print("Invalid input. Enter valid numbers and one of +, -, *, /.")

    elif choice == "2":
        if len(expressions) == 0:
            print("No calculations saved yet.")
        else:
            idx = 0
            while idx < len(expressions):
                print(
                    str(idx + 1)
                    + ". "
                    + expressions[idx]
                    + " = "
                    + str(results[idx])
                )
                idx = idx + 1

    elif choice == "3":
        if len(results) == 0:
            print("No calculations to summarize yet.")
        else:
            total_count = len(results)
            plus_count = 0
            minus_count = 0
            mul_count = 0
            div_count = 0

            max_mag = magnitudes[0]
            max_expr = expressions[0]
            max_res = results[0]

            i = 0
            while i < len(results):
                if operators[i] == "+":
                    plus_count = plus_count + 1
                elif operators[i] == "-":
                    minus_count = minus_count + 1
                elif operators[i] == "*":
                    mul_count = mul_count + 1
                elif operators[i] == "/":
                    div_count = div_count + 1

                if magnitudes[i] > max_mag:
                    max_mag = magnitudes[i]
                    max_expr = expressions[i]
                    max_res = results[i]

                i = i + 1

            print("Total calculations: " + str(total_count))
            print(
                "Operators -> +: "
                + str(plus_count)
                + ", -: "
                + str(minus_count)
                + ", *: "
                + str(mul_count)
                + ", /: "
                + str(div_count)
            )
            print("Largest magnitude result: " + max_expr + " = " + str(max_res))

    elif choice == "4":
        running = False
        print("Goodbye!")

    else:
        print("Please enter 1, 2, 3, or 4.")
