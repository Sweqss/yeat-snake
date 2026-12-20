import pygame
import random
import subprocess
import sys

PLAYLIST_URI = ""

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
BLOCK_SIZE = 20
SPEED = 12

BLACK = (15, 15, 15)
GREEN = (57, 255, 20)
DARK_GREEN = (30, 180, 10)
RED = (255, 50, 50)
WHITE = (255, 255, 255)

def start_spotify():
    if PLAYLIST_URI:
        script = f'''
        tell application "Spotify"
            set shuffling to true
            play track "{PLAYLIST_URI}"
        end tell
        '''
        subprocess.Popen(["osascript", "-e", script])

def next_song():
    script = '''
    tell application "Spotify"
        next track
        delay 0.1
        play
    end tell
    '''
    subprocess.Popen(["osascript", "-e", script])

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake with Yeat - New song every 5 apples")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24, bold=True)

def random_apple():
    x = random.randrange(0, WINDOW_WIDTH, BLOCK_SIZE)
    y = random.randrange(0, WINDOW_HEIGHT, BLOCK_SIZE)
    return [x, y]

def game():
    start_spotify()
    
    snake = [[300, 300], [280, 300], [260, 300]]
    direction = "RIGHT"
    apple = random_apple()
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_UP or event.key == pygame.K_w) and direction != "DOWN":
                    direction = "UP"
                elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and direction != "UP":
                    direction = "DOWN"
                elif (event.key == pygame.K_LEFT or event.key == pygame.K_a) and direction != "RIGHT":
                    direction = "LEFT"
                elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and direction != "LEFT":
                    direction = "RIGHT"

        head_x, head_y = snake[0]
        if direction == "UP":
            head_y -= BLOCK_SIZE
        elif direction == "DOWN":
            head_y += BLOCK_SIZE
        elif direction == "LEFT":
            head_x -= BLOCK_SIZE
        elif direction == "RIGHT":
            head_x += BLOCK_SIZE

        new_head = [head_x, head_y]

        if (head_x < 0 or head_x >= WINDOW_WIDTH or 
            head_y < 0 or head_y >= WINDOW_HEIGHT or 
            new_head in snake):
            return score 

        snake.insert(0, new_head)

        if new_head == apple:
            score += 1
            apple = random_apple()
            
            if score % 5 == 0:
                next_song()
        else:
            snake.pop() 

        screen.fill(BLACK)
        
        pygame.draw.rect(screen, RED, (apple[0], apple[1], BLOCK_SIZE, BLOCK_SIZE))
        
        for index, part in enumerate(snake):
            color = GREEN if index == 0 else DARK_GREEN
            pygame.draw.rect(screen, color, (part[0], part[1], BLOCK_SIZE - 1, BLOCK_SIZE - 1))

        until_next_track = 5 - (score % 5)
        text = font.render(f"Apples: {score}  |  New song in: {until_next_track}", True, WHITE)
        screen.blit(text, (15, 15))

        pygame.display.flip()
        clock.tick(SPEED)

while True:
    final_score = game()
    screen.fill(BLACK)
    game_over_text = font.render(f"Game Over! Apples: {final_score} - SPACE to restart", True, RED)
    text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2))
    screen.blit(game_over_text, text_rect)
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                waiting = False
