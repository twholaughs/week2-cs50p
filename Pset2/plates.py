def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if s[0:2].isalpha and s.isalnum() and len(s)>=2 and len(s)<=6:
        
        num=[]
        for i in range(len(s)):   
            if s[i].isnumeric():
                num.append(s[i])
                if s[i:][-1].isalpha():
                    return False
        if len(num)>0:
            if num[0]=="0":
                return False
        
        return True

    else:
        return False


main()



