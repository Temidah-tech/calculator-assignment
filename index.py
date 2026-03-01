# option = "   hello  "
# print(option.strip())


print('***WELCOME TO TEMIDA CALCULATOR***')
print("""
What operation do you want to perform?
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. exit
""")

firstnumber = input("Enter First number: ")
option = (input("Select operator: "))
secondnumber = input("Enter Second number: ")

if(option == "5"):
    exit()
    
if(option == "1"):
    operand = "+"
    soln = int(firstnumber) + int(secondnumber)
elif(option == "3"):
    operand = "X"
    soln = int(firstnumber) * int(secondnumber)
elif(option == "2"):
    operand = "-"
    soln = int(firstnumber) - int(secondnumber)
elif(option == "4"):
    operand = "/"
    soln = int(firstnumber) / int(secondnumber)
else:
    print("Invalid option...")

print(f'{firstnumber} {operand} {secondnumber} = {soln}.')

