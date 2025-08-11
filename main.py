import pygame
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Rectangle Movement")
screen.fill((0, 0, 0))
blue = (0, 0, 255)
red = (255, 0, 0)
rect1 = pygame.Rect(50, 50, 50, 50)
rect2 = pygame.Rect(200, 50, 50, 50)
rect2_speed = 1
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rect2.x -= rect2_speed
    if keys[pygame.K_RIGHT]:
        rect2.x += rect2_speed
    if keys[pygame.K_UP]:
        rect2.y -= rect2_speed
    if keys[pygame.K_DOWN]:
        rect2.y += rect2_speed
    if rect2.x < 0:
        rect2.x = 0
    if rect2.x > 640 - rect2.width:
        rect2.x = 640 - rect2.width
    if rect2.y < 0:
        rect2.y = 0
    if rect2.y > 480 - rect2.height:
        rect2.y = 480 - rect2.height
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, blue, rect1)
    pygame.draw.rect(screen, red, rect2)
    pygame.display.flip()
pygame.quit()
