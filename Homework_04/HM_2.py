import turtle


def koch_curve(t, order, length):
    if order == 0:
        t.forward(length)
        return

    for angle in (60, -120, 60, 0):
        koch_curve(t, order - 1, length)
        t.left(angle)


def koch_snowflake(t, order, length):
    for _ in range(3):
        koch_curve(t, order, length)
        t.right(120)


def main():
    depth = int(input("Введіть рівень рекурсії: "))

    screen = turtle.Screen()
    screen.setup(width=1000, height=800)
    screen.title("Сніжинка Коха")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-250, 150)
    t.pendown()

    koch_snowflake(t, depth, 10)

    screen.mainloop()


if __name__ == "__main__":
    main()