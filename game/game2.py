import random

WIDTH = 15
HEIGHT = 10

def generate_maze(width, height):
    maze = [['#' for _ in range(width)] for _ in range(height)]

    def carve(x, y):
        directions = [(2,0), (-2,0), (0,2), (0,-2)]
        random.shuffle(directions)
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 < nx < width-1 and 0 < ny < height-1 and maze[ny][nx] == '#':
                maze[ny-dy//2][nx-dx//2] = ' '
                maze[ny][nx] = ' '
                carve(nx, ny)

    maze[1][1] = ' '
    carve(1,1)
    maze[height-2][width-2] = 'E'
    return maze

def print_maze(maze, px, py):
    for y in range(len(maze)):
        row = ""
        for x in range(len(maze[0])):
            if x == px and y == py:
                row += "P"
            else:
                row += maze[y][x]
        print(row)

def game():
    maze = generate_maze(WIDTH, HEIGHT)
    px, py = 1, 1

    while True:
        print("\n" * 5)
        print_maze(maze, px, py)
        move = input("WASD 移动，Q 退出：").lower()

        dx, dy = 0, 0
        if move == 'w': dy = -1
        elif move == 's': dy = 1
        elif move == 'a': dx = -1
        elif move == 'd': dx = 1
        elif move == 'q': break

        nx, ny = px + dx, py + dy

        if maze[ny][nx] != '#':
            px, py = nx, ny

        if maze[py][px] == 'E':
            print("\n恭喜你逃出迷宫！🎉")
            break

game()
