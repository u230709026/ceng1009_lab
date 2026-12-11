#
#
#
#
# def harf_tablosu():
#     cumle = input("Please enter a sentence: ")
#     cumle = cumle.lower()
#     alfabe = "abcdefghijklmnopqrstuvwxyz"
#     for harf in alfabe:
#         sayi = cumle.count(harf)
#         if sayi > 0:
#             print(harf, sayi)
#
#
# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] = inventory[fruit] + quantity
#     else:
#         inventory[fruit] = quantity
#
#
#
# def translator(sentence):
#     pirate = {"sir": "matey", "hotel": "fleabag inn", "student": "swabbie",
#               "boy": "matey", "madam": "proud beauty",
#               "professor": "foul blaggart", "hello": "avast",
#               "students": "swabbies"}
#     words = sentence.split()
#     result = []
#     for word in words:
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
#
#
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#           "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
#
#
# def average(scores):
#     total = 0
#     for s in scores:
#         total = total + s
#     return total / len(scores)
#
#
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
#
#
# def reportCard(grades):
#     for name in grades:
#         avg = average(grades[name])
#         print(name, round(avg, 1), getGrade(avg))
#
#
#
# def topStudent(grades):
#     best_name = ""
#     best_avg = -1
#     for name in grades:
#         avg = average(grades[name])
#         if avg > best_avg:
#             best_avg = avg
#             best_name = name
#     return best_name
#
#
# def addScore(grades, name, score):
#     grades[name].append(score)
#
#
# ayse = grades["Ayşe"]
# addScore(grades, "Ayşe", 100)
# print(ayse)
#
#
#
# def wordCount(text):
#     counts = {}
#     words = text.lower().split()
#     for w in words:
#         if w in counts:
#             counts[w] = counts[w] + 1
#         else:
#             counts[w] = 1
#     return counts
#
#
#
# def mostCommon(counts):
#     best_word = ""
#     best_count = 0
#     for w in counts:
#         if counts[w] > best_count:
#             best_count = counts[w]
#             best_word = w
#     return best_word
#
#
#
# def palindromeWords(counts):
#     result = []
#     for w in counts:
#         if len(w) >= 2 and w == w[::-1]:
#             result.append(w)
#     return result
#
#
#
# harf_tablosu()