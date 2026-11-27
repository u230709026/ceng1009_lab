# def fizz_buzz(n):
#     for i in range(1,n+1):
#         if i%3==0:
#             print("Fizz")
#             i+=i
#         elif i%5 == 0:
#             print("Buzz")
#             i+=i
#         elif i%15 == 0:
#             print("FizzBuzz")
#             i+= i
#         else:
#             print(i)
#             i+= i
#
#
# fizz_buzz(16)





# def digit_sum(n):
#     total= 0
#     while n>0:
#         total += n%10
#         n = n//10
#     return total
#
#
# print(digit_sum(12345))


# def alternate_cases(s):
#     result =""
#     for i in range(len(s)):
#         if i% 2==0:
#             result += s[i].upper()
#         else:
#             result += s[i].lower()
#     return result
#
#
# print(alternate_cases("elma"))

# import turtle
# def draw_polygon(t,sides,length):
#
#
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
# tess = turtle.Turtle()
# tess.speed(0)
# tess.pensize(3)
# wn =turtle.Screen()
# wn.bgcolor("lightgreen")
# colors= ["red","yellow","blue"]
# for i in range(3):
#     tess.penup()
#     tess.goto(-150+i*120,0)
#     tess.pendown()
#     tess.color(colors[i])
#     draw_polygon(tess,i+3,60)
#
# wn.exitonclick()
#
#


#
# import turtle
#
#
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
#
# t = turtle.Turtle()
# t.speed(0)
# t.pencolor("black")
#
# for i in range(5):
#     if i % 2 == 0:
#         color = "red"
#     else:
#         color = "blue"
#     t.penup()
#     t.goto(-165 + i * (50 + 20), -25)
#     t.pendown()
#     filled_square(t, 50, color)
#
#
# screen.exitonclick()




#
#
# import turtle
#
#
# def draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
#
# t = turtle.Turtle()
# t.speed(0)
# t.pensize(2)
#
# for i in range(12):
#     draw_square(t, 80)
#     t.left(360 / 12)
#
# screen.exitonclick()


#
#
#
# import turtle
#
#
# def draw_square(t, x, y, size, filled):
#     t.penup()
#     t.goto(x, y)
#     t.setheading(0)
#     t.pendown()
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
#
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
#
# t = turtle.Turtle()
# t.speed(0)
# t.pencolor("black")
# t.fillcolor("black")
#
# size = 40
# for row in range(6):
#     for col in range(6):
#         x = -120 + col * size
#         y = -120 + row * size
#         filled = (row + col) % 2 == 0
#         draw_square(t, x, y, size, filled)
#
# screen.exitonclick()






