def new_value(current_value, button):
    if button == "[bksp]":
        return current_value // 10

    if button == "[oct]":
        return int(oct(current_value)[2:])

    if button[2:4] == "->" and button[1].isdigit() and button[4].isdigit():
        return int(str(current_value).replace(button[1], button[4]))

    if button[1] == "/" and button[2].isdigit() :
        return current_value // int(button[2])

    if button[1] == "*" and button[2].isdigit() :
        return current_value * int(button[2])

    if button[1].isdigit():
        return current_value * 10 + int(button[1])


def press_button(buttons, n):
    # Day 5 part 1 solution
    if n == 0:
        return {0}

    values = press_button(buttons, n - 1)

    for value in values.copy():
        for button in buttons:
            values.add(new_value(value, button))

    return values


def press_buttons(buttons):
    # Day 5 part 2 solution
    values = {0}
    previous_values = set()

    while values != previous_values:
        previous_values = values.copy()

        for value in previous_values:
            for button in buttons:
                new = new_value(value, button)
                if new < 10000:
                    values.add(new)

    return values


with open("day05_input.txt", "r") as file:
    buttons = file.readline().split(" ")

print(sum(press_button(buttons, 3)))
print(sum(press_buttons(buttons)))
