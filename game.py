import pygame,random
from random import randint
playerSize = 100


class cube:
    def __init__(self, x, y, sizeX, sizeY, kleur):
        self.sizeX = sizeX
        self.sizeY = sizeY
        self.x = x
        self.y = y
        self.kleur = kleur
    def draw(self, screen):
        pygame.draw.rect(screen,self.kleur,(self.x,self.y,self.sizeX,self.sizeY))


pygame.init()
pygame.font.init()
pygame.display.set_caption("Geometry Dash Clone")
music = pygame.mixer.music.load("KSI - Thick Of It (Lyrics) ft. Trippie Redd.mp3")
pygame.mixer.music.play(-1)

screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 30)


floor = cube(0, 630, 1280, 90, (120, 0, 255))
player = cube(200, 300, playerSize, playerSize,(255, 110, 20))

running = True
jumping = False
grounded = False
speed = 0
gravity = 0.8
# voor normale jump power moet hier jump_power = -15 staan en moet je jump_power = randint(-20,-5) weghalen ez

while running:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and grounded:
        jump_power = randint(-20,-5)
        speed = jump_power
        grounded = False

    speed += gravity
    player.y += speed

    if player.y + playerSize >= floor.y:
        player.y = floor.y - playerSize
        grounded = True
    else:
        grounded = False
    
    screen.fill((22, 0, 46))
    floor.draw(screen)
    player.draw(screen)

    pygame.display.flip()
    clock.tick(60)
    


pygame.quit()