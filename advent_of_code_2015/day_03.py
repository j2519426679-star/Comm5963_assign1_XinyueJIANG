# part 1
with open('input/day_03.txt', 'r') as file_object:
    input_text = file_object.read().strip()

x = 0
y = 0
visited = set()
visited.add((x, y))

for move in input_text:
    if move == '^':
        y += 1
    elif move == 'v':
        y -= 1
    elif move == '>':
        x += 1
    elif move == '<':
        x -= 1

    visited.add((x, y))

print(f"Part 1's answer (Total houses visited): {len(visited)}")

# part 2
santa_x, santa_y = 0, 0
robo_x, robo_y = 0, 0

visited = set()
visited.add((0, 0))

for index, move in enumerate(input_text):
    if index % 2 == 0:
        if move == '^': santa_y += 1
        elif move == 'v': santa_y -= 1
        elif move == '>': santa_x += 1
        elif move == '<': santa_x -= 1
        visited.add((santa_x, santa_y))
    else:
        if move == '^': robo_y += 1
        elif move == 'v': robo_y -= 1
        elif move == '>': robo_x += 1
        elif move == '<': robo_x -= 1
        visited.add((robo_x, robo_y))

print(f"Part 2's answer: {len(visited)}")