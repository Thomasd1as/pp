# text = "Python არის მარტივი, Python არის ძლიერი და Python პოპულარულია."
# text = text.lower()
# text = text.replace(",", "").replace(".", "")
# text = text.split()
# counts = {}
# for word in text:
#     counts[word] = counts.get(word, 0) + 1
# for word, count in counts.items():
#     print(f"{word}: {count}")
# most_popular = ""
# most_count = 0
# for word in counts:
#     if counts[word] > most_count:
#         most_popular = word
#         most_count = counts[word]
# print(f"ყველაზე პოპულალური სიტყვაა: {most_popular}: {most_count} ჯერ")
# print(f"განსხვავებული სიტყვების რაოდენობაა {len(counts)}")

prices = {"ლეპტოპი": 2500, "მაუსი": 40, "კლავიატურა": 120, "მონიტორი": 650}
stock = {"ლეპტოპი": 2, "მაუსი": 10, "კლავიატურა": 1, "მონიტორი": 3}

orders = [
    ("ნინო", "ლეპტოპი", 1),
    ("გიორგი", "მაუსი", 3),
    ("ანა", "კლავიატურა", 1),
    ("ნინო", "მაუსი", 2),
    ("გიორგი", "კლავიატურა", 1),
    ("ანა", "ტელეფონი", 1),
    ("ლუკა", "ლეპტოპი", 1),
    ("ლუკა", "მონიტორი", 5),
]
expenses = {}
failed = set()
for name,product, quantity,  in orders:
    if product not in stock:
        print(f"{name}: {product} არ არის მარაგში")
        failed.add(name)
    elif quantity > stock[product]:
        print(f"{name}: {product} მარაგში მცოლოდ {stock[product]} ცალია")
        failed.add(name)
    else:
        stock[product] -= quantity
        total = prices[product] * quantity
        print(f"{name}:{product}x {quantity}={total} ლარი")
        expenses[name] = expenses.get(name, 0) + total
for name, amount in expenses.items():
    print(f"{name}: {amount} ლარი")
print(f"ჯამური შემოსავალი : {sum(expenses.values())} ლარი")
sold_out = []
for product, amount in stock.items():
    if amount == 0:
        sold_out.append(product)
print(f"ამოიწურა : {sorted(sold_out)}")
print(f"წარუმატებელი შეკვეტა ჰქონდათ: {sorted(failed)}")
