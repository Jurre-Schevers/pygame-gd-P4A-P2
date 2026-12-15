import pygame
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

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 30)

floor = cube(0, 630, 1280, 90, "black")
player = cube(200, 300, playerSize, playerSize, "green")

running = True
jumping = False
grounded = False

while running:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    if player.y + playerSize < floor.y:
        grounded = False
    else:
        grounded = True

    if not grounded and not jumping:
        player.y += 10
    else:
        player.y = floor.y - playerSize

    screen.fill("white")
    floor.draw(screen)
    player.draw(screen)

    pygame.display.flip()
    clock.tick(60)
    


pygame.quit()