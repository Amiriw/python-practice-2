name=input("Enter your name:")
product=""
subtotal=0.0
count=0
while product!="done":
    product=input("Enter product name (or 'done' to finish) :")
    if product == "done":
        break
    price=int(input("Enter product price:"))
    subtotal=subtotal+price
    count+=1
print(f"Customer : {name.upper()}")
print(f"Items : {count}")
print(f'Subtotal : {subtotal} KZT')

disount=0
tier=""
if subtotal<3000:
    discount=0
    tier="No Discount"
elif subtotal>=3000 and subtotal<7000:
    discount=0.05
    tier="Small Discount"
elif subtotal>7000:
    discount=0.15
    tier="Medium Discount"

print("-------------------")
print(f'Discount Tier : {tier}')
print(f'Discount : {discount*subtotal} KZT')
print(f"Total : {subtotal-discount*subtotal} KZT")

print(f"Name uppercase : {name.upper()}")
print(f"Name lowercase : {name.lower()}")
print(f'Name length: {len(name)}')
if len(name)>5:
    print("long name")
else:
    print("short name")