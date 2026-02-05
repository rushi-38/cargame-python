import math
import pygame
import random
from pygame import mixer
pygame.init()

screen = pygame.display.set_mode((800, 755))
pygame.display.set_caption("car_game by rushi38")
icon = pygame.image.load("icon.png").convert_alpha()
pygame.display.set_icon(icon)

background = pygame.image.load("road.png")


def game_over_text():
    over_font = pygame.font.Font("freesansbold.ttf", 64)
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))
    show_score(300, 350)

score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)

def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def background_image():
    screen.blit(background, (0, 0))

# Player
playerimg = pygame.image.load("car.png").convert_alpha()
playerx = 300
playery = 480
player_change = 0

def player(x, y):
    screen.blit(playerimg, (x, y))

# Enemy setup
enemyimg = []
enemyx = []
enemyy = []
enemyy_change = []
numbers = [510,0, 270]  # possible starting X positions

# Collision check
def iscollision(px, py, ex, ey):
    dis = math.sqrt((ex - px) ** 2 + (ey - py) ** 2)
    return dis < 180  # Adjust collision distance based on image size

for i in range(2):
    enemyimg.append(pygame.image.load("enemyc.png").convert_alpha())
    enemyx.append(random.choice(numbers))
    enemyy.append(random.randint(-400, -10))
    enemyy_change.append(3)

def enemy(x, y, i):
    screen.blit(enemyimg[i], (x, y))

running = True
game_over = False  # NEW FLAG

while running:
    screen.fill((0, 0, 0))
    background_image()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over:  # Only allow movement when game is active
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player_change = -3
                if event.key == pygame.K_RIGHT:
                    player_change = 3
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_RIGHT, pygame.K_LEFT):
                    player_change = 0

    if not game_over:
        # Update player position
        playerx += player_change
        if playerx < 0:
            playerx = 0
        elif playerx > 550:
            playerx = 550

        # Update enemies
        for i in range(2):
            enemyy[i] += enemyy_change[i]

            if enemyy[i] > 755:
                enemyy[i] = random.randint(-300, -150)
                new_x = random.choice(numbers)
                # SHORT ANTI-OVERLAP FIX
                while i > 0 and new_x == enemyx[i - 1]:
                    new_x = random.choice(numbers)
                enemyx[i] = new_x
                score_value += 1

            enemy(enemyx[i], enemyy[i], i)

            if iscollision(playerx, playery, enemyx[i], enemyy[i]):
                explosion_sound = mixer.Sound("collision.mp3")
                explosion_sound.play()
                game_over = True
                break
    else:
        game_over_text()

    if not game_over:
        show_score(10, 10)

    player(playerx, playery)
    pygame.display.update()
