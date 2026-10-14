# word = input("შეიყვანე სიტყვა :")
# symbol = input("შეიყვანე სიმბოლო :")
# count = 0
# for letter in word:
#     if letter == symbol:
#         count = count + 1
#
# print("სიტყვაში :", word, "სიმბოლო", symbol, "გვხვდება", count, "ჯერ")



for i in range(3):
    password = input("შეიყვანე პაროლი")
    if password == "":
        print("ცარიელი სტრინგი, დარჩენილი მცდელობაა :",3 - i -1)
        continue
    if password == "python2024" :
        print("შესვლა დაშვებულია")
        break
    else:
        print("არასწორი პაროლი, დარჩენილი მცდელობაა:", 3 - i -1)
else:
    print("ანგარიში დაბლოკილია")


