dgt1 = float(input())
operation = input()
dgt2 = float(input())    

result = dgt1 + dgt2

if operation == "+":
    result = dgt1 + dgt2
elif operation == "-":
    result = dgt1 - dgt2
elif operation == "*":
    result = dgt1 * dgt2
elif operation == "/":
    result = dgt1 / dgt2
else:
    result = "Invalid operation"     

if result == float(result):
    print(float(result))   
if result == str(result):
    print(str(result))     