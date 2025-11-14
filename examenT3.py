lab = [
    [1, 1, 1, 1, 99, 1, 1, 1, 'I'],
    [1, 99, 99, 99, 1, 99, 1, 99, 99],
    [1, 1, 1, 99, 1, 1, 1, 99, 1],
    [99, 1, 99, 1, 99, 99, 1, 99, 99],
    [1, 1, 1, -1, 1, -1, 1, 1, 99],
    [-2, 99, 99, 1, 99, 99, 1, 99, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 1],
    [99, 1, 99, 99, 99, 2, 99, 1, 99],
    ['F', 1, 1, 3, 1, 1, 1, 99, 1]
]

start = (0, 8)     # celda verde
end   = (8, 0)     # celda roja
MAX_E = 18

path = [[0]*9 for _ in range(9)]
moves = [(0,-1),(1,0),(-1,0),(0,1)]  # izq, abajo, arriba, der

def valid(x,y):
    return 0 <= x < 9 and 0 <= y < 9 and lab[x][y] != 99

def bt(x,y,e):
    if (x,y) == end:
        path[x][y] = 1
        return True

    path[x][y] = 1

    for dx,dy in moves:
        nx, ny = x+dx, y+dy
        if valid(nx,ny) and path[nx][ny] == 0:

            val = lab[nx][ny]
            ne = e

            if isinstance(val, int):  # números gastan o reponen
                ne -= val

            if ne < 0 or ne > MAX_E:
                continue

            if bt(nx,ny,ne):
                return True

    path[x][y] = 0
    return False

print("Laberinto:")
for r in lab: print(r)

print("\nBuscando camino...\n")

if bt(start[0], start[1], MAX_E):
    print("¡Camino encontrado!\n")
    for r in path: print(r)
else:
    print("No existe un camino posible con 18 unidades de energía.")
