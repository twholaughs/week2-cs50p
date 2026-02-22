uinput=input("Input: ")
out=""
for i in uinput:
    if i.lower()=="a" or i.lower()=="e" or i.lower()=="i" or i.lower()=="u" or i.lower()=="o":
        out+=""
    else:
        out+=i
print(f'Output: {out}')