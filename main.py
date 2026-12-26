def greet():
    print("hello, welcome to my delecious lemonade stand.")
greet()
price_per_cup = float(input("what's the price or 1 cup..:"))
number_of_cups_sold = int(input("how many cups have you sold..:"))
def calculate_total(price , cups_sold):
    return price * cups_sold
total_revinue = calculate_total( price_per_cup , number_of_cups_sold)
print(total_revinue)
round_total = round(total_revinue)
print(round_total)
round_total = round(total_revinue)
print("you total bill is " , round_total )
amount_recieved = int(input("enter the amount you are paying:"))
def calculate_change(a , b):
    if a > b:
        change = a - b
        print("you have paid " , change , "less")
    else:
        change = b - a 
        print("the remaining change is:" , change)
calculate_change(round_total , amount_recieved)


