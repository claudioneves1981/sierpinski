
import pygame

screen = pygame.display.set_mode((726, 700))

max_r =31
p = [[0 for _ in range(max_r)] for _ in range(max_r)]

r = 1
c = 1
p[0][0] = 1

for r in range(max_r):
    p[r][0] = 1
    for c in range(r):
        p[r][c] = (p[r-1][c] + p[r-1][c-1]) % 2

w = 7.0
h = 250.0

spx = 14.0
spy = 9.0

sx = 320.0
sy = 40.0

x = 0
final_y = 0
base_y = 0
cur_y = 0
cur_h = 0

t = 0

while True:
    if t < 1.0:
        t = t + 0.002
    else:
        t =1.0  

    cur_h = h * t

    for r in range(max_r):
         for c in range(r): 
            if p[r][c] == 1:
                x = sx +(c - r/2.0) * spx
                final_y = sy + r * spy
                base_y = final_y + h
                cur_y = base_y - cur_h
                pygame.draw.line(screen, (0, 255, 0), (x-w, cur_y), (x, base_y))
                pygame.draw.line(screen, (255, 0, 0), (x, cur_y), (x+w, base_y))
                pygame.draw.ellipse(screen, (0, 0, 255), (x, cur_y, w, w*0.4))
       
    pygame.display.flip()
    pygame.time.delay(100)