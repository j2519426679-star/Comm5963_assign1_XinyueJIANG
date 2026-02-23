# part 1
grid = [[0 for _ in range(1000)] for _ in range(1000)]

with open('input/day_06.txt', 'r') as file_object:
    lines = file_object.readlines()

for line in lines:
    parts = line.split()

    start_coords = parts[-3].split(',')
    end_coords = parts[-1].split(',')

    x1, y1 = int(start_coords[0]), int(start_coords[1])
    x2, y2 = int(end_coords[0]), int(end_coords[1])

    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if "turn on" in line:
                grid[x][y] = 1
            elif "turn off" in line:
                grid[x][y] = 0
            elif "toggle" in line:
                grid[x][y] = 1 - grid[x][y]

total_lit = sum(row.count(1) for row in grid)
print(f"Part 1's answer (Total lights lit): {total_lit}")

# part 2
grid = [[0 for _ in range(1000)] for _ in range(1000)]

with open('input/day_06.txt', 'r') as file_object:
    lines = file_object.readlines()

for line in lines:
    parts = line.split()
    start_coords = parts[-3].split(',')
    end_coords = parts[-1].split(',')

    x1, y1 = int(start_coords[0]), int(start_coords[1])
    x2, y2 = int(end_coords[0]), int(end_coords[1])

    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if "turn on" in line:
                grid[x][y] += 1
            elif "turn off" in line:
                grid[x][y] = max(0, grid[x][y] - 1)
            elif "toggle" in line:
                grid[x][y] += 2

total_brightness = sum(sum(row) for row in grid)
print(f"Part 2's answer (Total brightness): {total_brightness}")