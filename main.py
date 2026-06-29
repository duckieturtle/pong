# Example file showing a basic pygame "game loop"
import pygame
import random
import math
pygame.init()

# configuration
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720
LINE_PLACEMENT = SCREEN_WIDTH/2
PADDLE_DISTANCE_FROM_SIDE = 10
PADDLE_WIDTH = 5
PADDLE_HEIGHT = 180
BALL_RADIUS = 10
BALL_SPEED = 5 * math.sqrt(2)
PADDLE_SPEED = 7
SCORE_FONT = pygame.font.SysFont("Arial", 50)
COMPUTER_MODE = False
NO_FUN_RANGE = 20

LEFT_WIN_IMAGE = SCORE_FONT.render("left win!", False, "green")
RIGHT_WIN_IMAGE = SCORE_FONT.render("right win!", False, "green")
MULTIPLAYER_IMAGE = SCORE_FONT.render("multiplayer mode", False, "green")
COMPUTER_IMAGE = SCORE_FONT.render("computer mode", False, "green")
# pygame setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

# game state
left_paddle_y = SCREEN_HEIGHT / 2 - PADDLE_HEIGHT / 2
right_paddle_y = SCREEN_HEIGHT / 2 - PADDLE_HEIGHT / 2
ball_x = SCREEN_WIDTH/2
ball_y = SCREEN_HEIGHT/2
ball_x_velocity = BALL_SPEED / math.sqrt(2)
ball_y_velocity = BALL_SPEED / math.sqrt(2)
left_score = 0
right_score = 0
game_on = False

def start_ball_direction():
    global ball_x_velocity, ball_y_velocity
    degrees = random.randint(0, 360)
    while degrees % 90 < NO_FUN_RANGE or degrees % 90 > 90 - NO_FUN_RANGE:
         degrees = random.randint(0, 360)
    x_on_circle = BALL_SPEED * math.cos(math.radians(degrees))
    y_on_circle = BALL_SPEED * math.sin(math.radians(degrees))
    ball_x_velocity = x_on_circle
    ball_y_velocity = y_on_circle

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    if game_on:
        # move paddles
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[pygame.K_w]:
            left_paddle_y -= PADDLE_SPEED
            if left_paddle_y < PADDLE_DISTANCE_FROM_SIDE:
                left_paddle_y = PADDLE_DISTANCE_FROM_SIDE
        if keys_pressed[pygame.K_s]:
            left_paddle_y += PADDLE_SPEED
            if left_paddle_y > SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT: 
                left_paddle_y = SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT
        if not COMPUTER_MODE:
            # control with the keys
            if keys_pressed[pygame.K_UP]:
                right_paddle_y -= PADDLE_SPEED
                if right_paddle_y < PADDLE_DISTANCE_FROM_SIDE:
                    right_paddle_y = PADDLE_DISTANCE_FROM_SIDE
            if keys_pressed[pygame.K_DOWN]:
                right_paddle_y += PADDLE_SPEED
                if right_paddle_y > SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT:
                    right_paddle_y = SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT
        else:
            if right_paddle_y + PADDLE_HEIGHT/2 > ball_y: 
                right_paddle_y -= PADDLE_SPEED * 0.7
                if right_paddle_y < PADDLE_DISTANCE_FROM_SIDE:
                    right_paddle_y = PADDLE_DISTANCE_FROM_SIDE
            if right_paddle_y + PADDLE_HEIGHT/2 < ball_y:
                right_paddle_y += PADDLE_SPEED * 0.7
                if right_paddle_y > SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT:
                    right_paddle_y = SCREEN_HEIGHT - PADDLE_DISTANCE_FROM_SIDE - PADDLE_HEIGHT
    
        # move ball
        ball_x += ball_x_velocity
        ball_y += ball_y_velocity
        ball_x_velocity += ball_x_velocity/abs(ball_x_velocity) * 1/100
        ball_y_velocity += ball_y_velocity/abs(ball_y_velocity) * 1/100
        # bounce off bottom of screen
        if ball_y + BALL_RADIUS >= SCREEN_HEIGHT:
            ball_y_velocity *= -1
        # bounce off top of screen
        if ball_y - BALL_RADIUS <= 0:
            ball_y_velocity *= -1
        # bounce off right paddle
        if ball_x >= SCREEN_WIDTH - PADDLE_DISTANCE_FROM_SIDE - PADDLE_WIDTH and (
            (ball_y - BALL_RADIUS > right_paddle_y and ball_y - BALL_RADIUS < right_paddle_y + PADDLE_HEIGHT)  or
            (ball_y + BALL_RADIUS > right_paddle_y and ball_y + BALL_RADIUS < right_paddle_y + PADDLE_HEIGHT)
        ):
            ball_x_velocity *= -1
            ball_x = SCREEN_WIDTH - PADDLE_DISTANCE_FROM_SIDE - PADDLE_WIDTH - BALL_RADIUS
        # bounce off left paddle
        if ball_x <= PADDLE_DISTANCE_FROM_SIDE + PADDLE_WIDTH and (
            (ball_y - BALL_RADIUS > left_paddle_y and ball_y - BALL_RADIUS < left_paddle_y + PADDLE_HEIGHT)  or
            (ball_y + BALL_RADIUS > left_paddle_y and ball_y + BALL_RADIUS < left_paddle_y + PADDLE_HEIGHT)
        ):
            ball_x_velocity *= -1
            ball_x = PADDLE_DISTANCE_FROM_SIDE + PADDLE_WIDTH + BALL_RADIUS
        # teleport to center
        if ball_x - BALL_RADIUS >= SCREEN_WIDTH - PADDLE_DISTANCE_FROM_SIDE - PADDLE_WIDTH:
            ball_x = SCREEN_WIDTH/2
            ball_y = SCREEN_HEIGHT/2
            left_score = left_score + 1
            start_ball_direction()
        if ball_x + BALL_RADIUS <= PADDLE_DISTANCE_FROM_SIDE + PADDLE_WIDTH:
            ball_x = SCREEN_WIDTH/2
            ball_y = SCREEN_HEIGHT/2
            right_score = right_score + 1
            start_ball_direction()
        if right_score >= 10:
            game_on = False
        if left_score >= 10:
            game_on = False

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
    pygame.draw.circle(screen, "white", (ball_x, ball_y), BALL_RADIUS)

    # score display
    left_score_image = SCORE_FONT.render(str(left_score), False, "white")
    right_score_image = SCORE_FONT.render(str(right_score), False, "white")
    screen.blit(left_score_image, (20, 20))
    screen.blit(right_score_image, (SCREEN_WIDTH - 20 - right_score_image.get_width(), 20))

    print(f"{left_score} vs. {right_score}")

    # popups
    if not game_on and (left_score >= 10 or right_score >= 10):
        if left_score >= 10:
            text_top_left = (SCREEN_WIDTH/2-LEFT_WIN_IMAGE.get_width()/2, SCREEN_HEIGHT/2-LEFT_WIN_IMAGE.get_height()/2)
            text_width = LEFT_WIN_IMAGE.get_width()
            text_height = LEFT_WIN_IMAGE.get_height()
        else:
            text_top_left = (SCREEN_WIDTH/2-RIGHT_WIN_IMAGE.get_width()/2, SCREEN_HEIGHT/2-RIGHT_WIN_IMAGE.get_height()/2)
            text_width = RIGHT_WIN_IMAGE.get_width()
            text_height = RIGHT_WIN_IMAGE.get_height()
        pygame.draw.rect(screen, "#014F12", (text_top_left[0], text_top_left[1], text_width, text_height))
        if left_score >= 10:
            screen.blit(LEFT_WIN_IMAGE, text_top_left)
        else:
            screen.blit(RIGHT_WIN_IMAGE, text_top_left)
        # detect when clicked
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = pygame.mouse.get_pressed()[0]
        if mouse_clicked and (
            mouse_pos[0] > text_top_left[0] and
            mouse_pos[0] < text_top_left[0] + text_width and
            mouse_pos[1] > text_top_left[1] and
            mouse_pos[1] < text_top_left[1] + text_height
        ):
            right_score = 0
            left_score = 0
            game_on = True
    if not game_on and (left_score == 0 and right_score == 0):
        screen.blit(COMPUTER_IMAGE,(
           SCREEN_WIDTH/2 - COMPUTER_IMAGE.get_width()/2,
           SCREEN_HEIGHT/2 - COMPUTER_IMAGE.get_height()/2 + 30
        ))
        screen.blit(MULTIPLAYER_IMAGE, (
            SCREEN_WIDTH/2 - MULTIPLAYER_IMAGE.get_width()/2,
            SCREEN_HEIGHT/2 - MULTIPLAYER_IMAGE.get_height()/2 - 30
        ))
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = pygame.mouse.get_pressed()[0]
        if mouse_clicked and (
            mouse_pos[0] > SCREEN_WIDTH/2 - COMPUTER_IMAGE.get_width()/2 and
            mouse_pos[0] < SCREEN_WIDTH/2 - COMPUTER_IMAGE.get_width()/2 + COMPUTER_IMAGE.get_width() and
            mouse_pos[1] > SCREEN_HEIGHT/2 - COMPUTER_IMAGE.get_height()/2 + 30 and
            mouse_pos[1] < SCREEN_HEIGHT/2 - COMPUTER_IMAGE.get_height()/2 + 30 + COMPUTER_IMAGE.get_height()
        ):
            right_score = 0
            left_score = 0
            game_on = True
            COMPUTER_MODE = True
        if mouse_clicked and (
            mouse_pos[0] > SCREEN_WIDTH/2 - MULTIPLAYER_IMAGE.get_width()/2 and
            mouse_pos[0] < SCREEN_WIDTH/2 - MULTIPLAYER_IMAGE.get_width()/2 + MULTIPLAYER_IMAGE.get_width() and
            mouse_pos[1] > SCREEN_HEIGHT/2 - MULTIPLAYER_IMAGE.get_height()/2 - 30 and
            mouse_pos[1] < SCREEN_HEIGHT/2 - MULTIPLAYER_IMAGE.get_height()/2 - 30 + MULTIPLAYER_IMAGE.get_height()
        ):
            right_score = 0
            left_score = 0
            game_on = True
            COMPUTER_MODE = False
    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
