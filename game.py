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

info = pygame.display.Info()
screenWidth = info.current_w
screenHeight = info.current_h
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 30)
running = True

floor = cube(0, screenHeight - screenHeight/8, screenWidth, screenHeight/8, "black")
player = cube(200, floor.y - playerSize, playerSize, playerSize, "green")

while running:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    screen.fill("white")

    floor.draw(screen)
    player.draw(screen)

    pygame.display.flip()
    clock.tick(60)
    


pygame.quit()