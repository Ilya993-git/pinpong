import pygame , random , time 
pole = pygame.display.set_mode(
    (500, 500)
)
BLUE = (200, 200, 255)
RED = (255, 70, 70)
Green = (162, 223, 115)
BLACK = (0, 0, 0)
YELLOW = (255,255,0)
ALEI = (135, 206, 235)

pole.fill(YELLOW)
clock = pygame.time.Clock()
class Area():
    def __init__(self, x, y, widht, height, color):
        self.rect = pygame.Rect(x, y, widht, height)
        self.color = color
    def set_color(self, new_color):
        self.color = new_color
    def fill(self):
        pygame.draw.rect(pole, self.color, self.rect)
    def outline(self, frame_color, thickness):
        pygame.draw.rect(pole, frame_color, self.rect, thickness)

    def collidepoint(self, x, y):
        return self.collidepoint(x, y)
    def colliderect(self, rec):
        return self.rect.colliderect(rec.rect)



class Picture(Area):
    def __init__(self, filename, x, y, widht, height, color):
        Area.__init__(self, x, y, widht, height, color)
        self.image = pygame.transform.scale(pygame.image.load(filename), (widht- 10, height- 10))

    
    def draw(self):
        self.fill()
        pole.blit(self.image, (self.rect.x + 5, self.rect.y + 5))


x, y = 10,10

boll = Picture('boll.png', 250, 350, 70, 70, YELLOW)
docka = Picture('docka.png', 200, 450, 170, 30, YELLOW)
x_shift = 25
count = 8
lines = 3
vrage = list()
for j in range(lines):

    for i in range(count):
        vrag = Picture('vrag.png', x, y, 60, 70, YELLOW)
        x +=60
        vrage.append(vrag)
    x = 10
    x += x_shift
    x_shift += 25
    y += 60
    count -= 1
dx, dy = 5, 5
move_right = False 
move_left = False
while True:
    boll.draw()
    docka.draw()
    for vrag in vrage :
        vrag.draw()
        if boll.colliderect(vrag):
            dy *= -1
            vrage.remove(vrag)
            vrag.fill()
        
    event  = pygame.event.wait()
    if event.type == pygame.QUIT:
            break
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RIGHT:
            move_right = True
        if event.key == pygame.K_LEFT:
            move_left = True
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_RIGHT:
            move_right = False
        if event.key == pygame.K_LEFT:
            move_left = False
    if move_right:
        docka.rect.x += 5
    if move_left:
        docka.rect.x -= 5
        
    boll.rect.x += dx 
    boll.rect.y += dy
    if boll.colliderect(docka):
        dy *= -1
    if boll.rect.x < 50 or boll.rect.x > 450:
        dx *= -1
    if boll.rect.y < 0:
        dy *= -1
    
    if boll.rect.y > 0:
        print('a')





    
    pygame.display.update()
    clock.tick(30)