import pygame
import random
import sys


pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball Game")


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BALL_COLOR = (255, 100, 0)
PADDLE_COLOR = (0, 255, 0)


BALL_RADIUS = 20
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 5 * random.choice([-1, 1])
ball_speed_y = 5 * random.choice([-1, 1])


PADDLE_WIDTH = 160
PADDLE_HEIGHT = 20
paddle_x = (WIDTH - PADDLE_WIDTH) // 2
paddle_y = HEIGHT - 40


score = 0
font = pygame.font.SysFont(None, 36)


clock = pygame.time.Clock()


def draw():
    screen.fill(BLACK)
    pygame.draw.circle(screen, BALL_COLOR, (int(ball_x), int(ball_y)), BALL_RADIUS)
    pygame.draw.rect(screen, PADDLE_COLOR, (paddle_x, paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    pygame.display.flip()


running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    mouse_x = pygame.mouse.get_pos()[0]
    paddle_x = mouse_x - PADDLE_WIDTH // 2
    # Keep paddle inside screen
    if paddle_x < 0:
        paddle_x = 0
    elif paddle_x + PADDLE_WIDTH > WIDTH:
        paddle_x = WIDTH - PADDLE_WIDTH

   
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    if ball_x - BALL_RADIUS <= 0 or ball_x + BALL_RADIUS >= WIDTH:
        ball_speed_x *= -1
    if ball_y - BALL_RADIUS <= 0:
        ball_speed_y *= -1

    if (paddle_y < ball_y + BALL_RADIUS < paddle_y + PADDLE_HEIGHT and
        paddle_x < ball_x < paddle_x + PADDLE_WIDTH and
        ball_speed_y > 0):
        ball_speed_y *= -1
        score += 1
 
        ball_speed_x *= 1.05
        ball_speed_y *= 1.05

    if ball_y - BALL_RADIUS > HEIGHT:
        print("Game Over! Final Score:", score)
        running = False

    draw()
    clock.tick(60)

pygame.quit()
sys.exit()
