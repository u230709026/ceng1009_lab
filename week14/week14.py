# with open("studentdata.txt") as f:
#     for line in f:
#         parts = line.split()
#         if not parts:
#             continue
#         name = parts[0]
#         grades = [float(x) for x in parts[1:]]
#         avg = sum(grades) / len(grades)
#         print(name, avg)
#
#
#
#
# with open("studentdata.txt") as f:
#     for line in f:
#         parts = line.split()
#         if not parts:
#             continue
#         name = parts[0]
#         grades = [float(x) for x in parts[1:]]
#         print(name, "min:", min(grades), "max:", max(grades))


# import turtle
#
# wn = turtle.Screen()
# t = turtle.Turtle()
# t.speed(0)
#
# with open("mystery.txt") as f:
#     for line in f:
#         parts = line.split()
#         if not parts:
#             continue
#         if parts[0] == "UP":
#             t.penup()
#         elif parts[0] == "DOWN":
#             t.pendown()
#         else:
#             x = float(parts[0])
#             y = float(parts[1])
#             t.goto(x, y)
#
# wn.exitonclick()




# with open("numbers.txt", "w") as f:
#     for i in range(5):
#         n = input("Sayi girin: ")
#         f.write(n + "\n")
#
# total = 0
# with open("numbers.txt") as f:
#     for line in f:
#         total += float(line)
#
# print("Toplam:", total)






# with open("python_text.txt") as f:
#     text = f.read()
#
# count = 0
# for word in text.split():
#     if word.strip(".,!?;:\"'()") == "Python":
#         count += 1
#
# print("Python kelimesi", count, "kez geciyor.")
#
#
#
#
#
#
#
#
# names = []
# with open("students.txt") as f:
#     for line in f:
#         name = line.strip()
#         if name:
#             names.append(name)
#
# names.sort()
#
# with open("sorted_students.txt", "w") as f:
#     for name in names:
#         f.write(name + "\n")
#
# print(names)
#
#
#
#
# def remove_blank_lines(source, destination):
#     with open(source) as src, open(destination, "w") as dst:
#         for line in src:
#             if line.strip() != "":
#                 dst.write(line)
#
# remove_blank_lines("messy.txt", "clean.txt")
# print("Bos satirlar silindi, sonuc clean.txt dosyasinda.")
#
#
#
#
#
#
# def filter_even(filename):
#     with open(filename) as f:
#         for line in f:
#             for item in line.split():
#                 number = int(float(item))
#                 if number % 2 == 0:
#                     print(number)
#
# filter_even("values.txt")