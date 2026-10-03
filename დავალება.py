#age = int(input("ასაკი: "))
#parent = input("მშობელთან ერთად ხართ? (კი/არა): ")

#if age >= 18 or (age >= 12 and parent == "კი" or " კი" or "კი "):
#    print("შესვლა დაშვებულია")
#else:
#    print("შესვლა აკრძალულია")

       #მეორე

a = int(input("პირველი რიცხვი: "))
b = int(input("მეორე რიცხვი: "))
c = int(input("მესამე რიცხვი: "))

if a >= b and a >= c:
    biggest = a
elif b >= a and b >= c:
        biggest = b
else:
    biggest = c

print("უდიდესი რიცხვია :" , biggest)
