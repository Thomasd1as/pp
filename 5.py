amount = (float(input("შეიყვანე რიცხვი")))
promo = input("პრომო კოდი")
if amount >= 200:
    discount = 20
elif 100 <= amount <= 199.99:
    discount = 10
elif 50 <= amount <= 99.99:
    discount = 5
else :
    discount = 0
print(f"ფასდაკლება:{discount} %")
discount_amount = amount * discount / 100
price = amount - discount_amount

if promo.upper() == "VIP":
    price = price - 5
    print("VIP კოდი: ფასდაკლება -5 ლარი")
print(f"საბოლოო ფასი:{price:.2f} ლარი")



# a = int(input("პირველი რიცხვი"))
# b = int(input("მეორე რიცხვი"))
# c = int(input("მესამე რიცხვი"))
# if a >= b and a >= c:
#     print(f"უდიდესი რიცხვია: {a}")
# elif b >= a and b >= c:
#     print(f"უდიდესი რიცხვია: {b}")
# else:
#     print(f"უდიდესი რიცხვია: {c}")


