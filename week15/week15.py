# def divide(a,b):
#     try:
#         print("program is starting")
#         result=a/b
#         print("the result is:" , result)
#     except ZeroDivisionError:
#         print("no 0 division")
#         print("program is finished")
# divide(10,4)
# divide(10,0)
#
# def readposint():
#     while True:
#         text = input("enter positive integer:")
#
#         try:
#             n = int(text)
#             if n >0 :
#                 return n
#             else:
#                 print(n,"is not positive integer")
#         except ValueError:
#             print(text,"is not an integer")
# number = readposint()
# print("the number you entered:",number)


# def calculate(text):
#     parts = text.split()
#     if len(parts) !=3:
#         return "hatalı ifade "
#     op = parts[1]
#     try:
#         a= float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a+b
#         elif op=="-":
#             result = a-b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "bilinmeyen işlem"
#     except ValueError:
#         return "not a number"
#     except ZeroDivisionError:
#         return "you cannot divide by zero"
#     return result
#
#
# while True:
#     text = input ("operation(to quit press q):")
#     if text == "q":
#         break
#     print(calculate(text))

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra bölme")
#     else:
#             print("Sonuç:", result)
#     finally:#her zaman çalışır.
#         print("İşlem tamam")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)




# def totalCost(prices, cart):
#     total = 0
#     for item, qty in cart.items():
#         try:
#             quantity = int(qty)
#         except ValueError:
#             print(item, "miktarı sayı değil, atlanıyor")
#             continue
#         try:
#             price = prices[item]
#         except KeyError:
#             print(item, "fiyat listesinde yok, atlanıyor")
#             continue
#         total += price * quantity
#     return total
# prices ={"elma":10,"muz":15,"armut":20}
# cart = {"elma":"3","muz":"iki","kiraz":"2","armut":"1"}
# print(totalCost(prices,cart))
#


#
# def withdraw(balance, amount):
#     if amount <= 0:
#         raise ValueError("Tutar pozitif olmalı")
#     if amount > balance:
#         raise ValueError("Yetersiz bakiye")
#     return balance - amount
#
# balance = 500
# try:
#     amount = int(input("Çekmek istediğiniz tutar: "))
#     balance = withdraw(balance, amount)
#     print("Yeni bakiye:", balance)
# except ValueError as e:
#     print(e)
#
#
#
#
#
# def c(x):
#     print("c başladı")
#     result = 10 // x
#     print("c bitti")
#     return result
# def b(x):
#     print("b başladı")
#     value = c(x)
#     print("b bitti")
#     return value
# def a(x):
#     try:
#         print("a başladı")
#         v = b(x)
#         print("Sonuç:", v)
#     except ZeroDivisionError:
#         print("a hatayı yakaladı")
#         print("a bitti")
# a(2)
# print("a(0)---")