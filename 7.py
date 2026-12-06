orders = ["ყავა", "ჩაი", "ყავა", "წვენი", "ჩაი", "ყავა", "წყალი"]
unique = []
for products in orders:
    if products not in unique:
        unique.append(products)

print(unique)

frequency = [(products, orders.count(products)) for products in unique]
print(frequency)
most_popular = ""
highest_count = 0
for products, count in frequency:
    if count > highest_count:
        highest_count = count
        most_popular = products
print(f"ყველაზე პოპულარული პროდუქტია: {most_popular} {highest_count}-ჯერ")
print(f"ბოლო შეკვეთები:", orders[-3:][::-1])