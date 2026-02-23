# part 1
with open('input/day_01.txt', 'r') as file_object:
    input_text = file_object.read()

up = input_text.count('(')
down = input_text.count(')')
final_floor = up - down
print(f"Part 1's answer: {final_floor}")

# part 2
current_floor = 0
for index, char in enumerate(input_text):
    if char == '(':
        current_floor += 1
    elif char == ')':
        current_floor -= 1

    if current_floor == -1:
        print(f"Part 2's answer: {index + 1}")
        break