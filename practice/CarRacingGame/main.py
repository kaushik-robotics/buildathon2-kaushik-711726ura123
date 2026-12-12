
import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

# Colours
GREEN = (30, 130, 50)
ROAD = (55, 55, 55)
WHITE = (255, 255, 255)
BLUE = (20, 100, 255)
RED = (230, 30, 30)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)

# Road
ROAD_LEFT = 180
ROAD_WIDTH = 440

# Fonts
font = pygame.font.SysFont("Arial", 30, bold=True)
big_font = pygame.font.SysFont("Arial", 55, bold=True)

# Player
player = pygame.Rect(370, 470, 55, 90)
player_speed = 7

# Enemy cars
enemies = []
enemy_speed = 5
spawn_timer = 0

# Game variables
score = 0
high_score = 0
road_offset = 0
game_state = "menu"


def draw_car(rect, colour):

    pygame.draw.rect(
        screen, colour, rect, border_radius=10
    )

    pygame.draw.rect(
        screen, (150, 210, 255),
        (rect.x + 10, rect.y + 15, 35, 22),
        border_radius=5
    )

    pygame.draw.rect(
        screen, (100, 170, 220),
        (rect.x + 10, rect.y + 55, 35, 18),
        border_radius=5
    )

    for y in [15, 60]:

        pygame.draw.rect(
            screen, BLACK,
            (rect.x - 5, rect.y + y, 9, 20)
        )

        pygame.draw.rect(
            screen, BLACK,
            (rect.x + 51, rect.y + y, 9, 20)
        )


def draw_road():

    global road_offset

    screen.fill(GREEN)

    pygame.draw.rect(
        screen, ROAD,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )

    pygame.draw.line(
        screen, WHITE,
        (ROAD_LEFT, 0),
        (ROAD_LEFT, HEIGHT), 5
    )

    pygame.draw.line(
        screen, WHITE,
        (ROAD_LEFT + ROAD_WIDTH, 0),
        (ROAD_LEFT + ROAD_WIDTH, HEIGHT), 5
    )

    for y in range(-100, HEIGHT, 100):

        pygame.draw.rect(
            screen, WHITE,
            (325, y + road_offset, 8, 50)
        )

        pygame.draw.rect(
            screen, WHITE,
            (465, y + road_offset, 8, 50)
        )

    road_offset = (road_offset + enemy_speed) % 100


def reset_game():

    global score, enemy_speed
    global enemies, spawn_timer, road_offset

    score = 0
    enemy_speed = 5
    enemies = []
    spawn_timer = 0
    road_offset = 0

    player.x = 370
    player.y = 470


def draw_text(text, font_type, colour, x, y):

    image = font_type.render(text, True, colour)
    screen.blit(image, (x, y))


running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:

                if game_state in ["menu", "gameover"]:
                    reset_game()
                    game_state = "playing"

    if game_state == "menu":

        screen.fill(GREEN)

        draw_text(
            "CAR RACING",
            big_font, YELLOW, 220, 180
        )

        draw_text(
            "Press ENTER to Start",
            font, WHITE, 250, 300
        )

        draw_text(
            "Arrow Keys or WASD to Drive",
            font, WHITE, 200, 370
        )

    elif game_state == "playing":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += player_speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= player_speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += player_speed

        player.clamp_ip(
            pygame.Rect(
                ROAD_LEFT + 8, 0,
                ROAD_WIDTH - 16, HEIGHT
            )
        )

        spawn_timer += 1

        if spawn_timer >= 45:

            lane = random.choice([220, 360, 500])

            enemies.append(
                pygame.Rect(lane, -100, 55, 90)
            )

            spawn_timer = 0

        for enemy in enemies[:]:

            enemy.y += enemy_speed

            if enemy.y > HEIGHT:
                enemies.remove(enemy)
                score += 1

        for enemy in enemies:

            if player.colliderect(enemy):
                game_state = "gameover"
                high_score = max(high_score, score)

        enemy_speed = min(12, 5 + score // 5)

        draw_road()

        for enemy in enemies:
            draw_car(enemy, RED)

        draw_car(player, BLUE)

        draw_text(
            f"Score: {score}",
            font, YELLOW, 20, 20
        )

        draw_text(
            f"Speed: {enemy_speed}",
            font, WHITE, 20, 60
        )

    elif game_state == "gameover":

        draw_road()

        for enemy in enemies:
            draw_car(enemy, RED)

        draw_car(player, BLUE)

        draw_text(
            "GAME OVER",
            big_font, RED, 220, 200
        )

        draw_text(
            f"Score: {score}",
            font, WHITE, 320, 290
        )

        draw_text(
            f"Best: {high_score}",
            font, YELLOW, 320, 340
        )

        draw_text(
            "Press ENTER to Restart",
            font, WHITE, 230, 420
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
