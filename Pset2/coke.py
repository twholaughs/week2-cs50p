
amount=50
print(f'Amount Due: {amount}')
while True:
    coin=int(input("Insert Coin: "))
    if coin==5 or coin==25 or coin ==10:
        amount-=coin
        if amount>0:
            print(f'Amount Due: {amount}')
        else:
            print(f'Change Owed: {amount*-1}')
            break
    else:
        print(f'Amount Due: {amount}')
