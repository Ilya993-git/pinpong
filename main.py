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

pole.fill(ALEI)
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
class Label(Area):
    def set_text(self, text, font_size=12, text_color=(0, 0, 0)):
        self.text_image = pygame.font.Font(None, font_size).render(text, True, text_color)
    def draw(self, shift_x=10, shift_y=30):
        self.fill()
        pole.blit(self.text_image,(self.rect.x+shift_x, self.rect.y+shift_y))

class Picture(Area):
    def __init__(self, filename, x, y, widht, height, color):
        Area.__init__(self, x, y, widht, height, color)
        self.image = pygame.transform.scale(pygame.image.load(filename), (widht, height))
    
    def draw(self):
        pole.blit(self.image, (self.rect.x, self.rect.y))

x, y = 10,10

boll = Picture('boll.png', 200, 200, 120, 100, YELLOW)
docka = Picture('docka.png', 300, 100, 200, 100, BLACK)

count = 8
lines = 3
vrage = list()
for j in range(lines):

    for i in range(count):
        vrag = Picture('vrag.png', x, y, 100, 100, RED)
        x +=60

    vrage.append(blok)
    x = 10
    x+= x_shift
    x_shift+= 25
    y += 10
    count -= 1

while True:
    vrage.draw()
    boll.draw()
    docka.draw()
    for bloks in vrage:
        blok.draw()
    event  = pygame.event.wait()
    if event.type == pygame.QUIT:
            break
    
    pygame.display.update()
    clock.tick(40)