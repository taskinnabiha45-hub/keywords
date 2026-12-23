def calculate_change(paid, price) :
    change = paid - price
    return change


snack_price = 25
print("=== SNAK VENDING MACHINE ===")
print(f"This sanack costs {snack_price} units. ")
print("Accepted coins : 1, 5, 10, 25\n")

total_inserted = 0
coins_inserted = 0

while True : 
    coin = int(input("Insert a coin (1, 5, 10, or 25) : "))

    if coin != 1 and coin != 5 and coin != 10 and coin != 25 : 
        print("Invalid coid, try again!\n")
        continue

    total_inserted += coins_inserted
    coins_inserted += 1
    print(f"Inserted {coin}, Total so far :  {total_inserted}\n")

    if total_inserted >= snack_price : 
        print("Enough money inserted!\n")
        break

change_due = calculate_change(total_inserted, snack_price)

print("Dispensing your snack....")
if change_due == 0 : 
    pass
else : 
    print(f"Here is your change : {change_due} units")


print("\n=== PURCHASE SUMMARY ===")
print("SNACK PRICE : ", snack_price)
print("COINS INSERTED : ", coins_inserted)
print("TOTAL PAID : ", total_inserted)
print("CHANGE GIVEN : ", change_due)
print("Thank you for your purchase!")