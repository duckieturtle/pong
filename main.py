# Example file showing a basic pygame "game loop"
import pygame

# configuration
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720
LINE_PLACEMENT = SCREEN_WIDTH/2
PADDLE_DISTANCE_FROM_SIDE = 10
PADDLE_WIDTH = 5
PADDLE_HEIGHT = 180

# pygame setup
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

# game state
left_paddle_y = SCREEN_HEIGHT / 2 - PADDLE_HEIGHT / 2
right_paddle_y = SCREEN_HEIGHT / 2 - PADDLE_HEIGHT / 2

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # move paddles
    keys_pressed = pygame.key.get_pressed()
    if keys_pressed[pygame.K_w]:
        left_paddle_y -= 5
        if left_paddle_y < PADDLE_DISTANCE_FROM_SIDE:
            left_paddle_y = PADDLE_DISTANCE_FROM_SIDE
    if keys_pressed[pygame.K_s]:
        left_paddle_y += 5
        if left_paddle_y > SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT:
            left_paddle_y = SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT
    if keys_pressed[pygame.K_UP]:
        right_paddle_y -= 5
        if right_paddle_y < PADDLE_DISTANCE_FROM_SIDE:
            right_paddle_y = PADDLE_DISTANCE_FROM_SIDE
    if keys_pressed[pygame.K_DOWN]:
        right_paddle_y += 5
        if right_paddle_y > SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT:
            right_paddle_y = SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")
    pygame.draw.line(screen, "#888888", (LINE_PLACEMENT, SCREEN_HEIGHT), (LINE_PLACEMENT, 0), width=3)
    # left paddle
    pygame.draw.rect(screen, "white", (
        PADDLE_DISTANCE_FROM_SIDE,
        left_paddle_y,
        PADDLE_WIDTH,
        PADDLE_HEIGHT
    ))
    # right paddle
    pygame.draw.rect(screen, "white", (
        SCREEN_WIDTH - PADDLE_DISTANCE_FROM_SIDE - PADDLE_WIDTH,
        right_paddle_y,
        PADDLE_WIDTH,
        PADDLE_HEIGHT
    ))
    # ball
    pygame.draw.circle(screen, "white", (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2), 7)

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
