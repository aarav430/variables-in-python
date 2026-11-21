
import pygame
import random
import math

pygame.init()

# WINDOW
WIDTH = 1000
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SAO: The First Floor")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 40)

# COLORS
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (40, 200, 80)
RED = (220, 50, 50)
BLUE = (60, 120, 255)
GOLD = (255, 210, 40)
DARK = (35, 45, 55)
GRASS = (65, 135, 75)

# PLAYER
player = pygame.Rect(480, 330, 35, 45)
player_speed = 5
player_hp = 100
max_hp = 100
player_level = 1
player_xp = 0
player_gold = 0
sword_damage = 25

# ENEMIES
enemies = []

def spawn_enemy():
    x = random.randint(50, WIDTH - 80)
    y = random.randint(100, HEIGHT - 80)

    enemies.append({
        "rect": pygame.Rect(x, y, 35, 35),
        "hp": 50,
        "max_hp": 50,
        "speed": 1.5
    })

for i in range(5):
    spawn_enemy()

# GAME VARIABLES
attack_cooldown = 0
kills = 0
quest_goal = 5
message = "Welcome to the First Floor!"
message_timer = 180
game_over = False

def draw_text(text, x, y, color=WHITE):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def attack():
    global player_xp, player_gold
    global kills, message, message_timer

    for enemy in enemies[:]:
        distance = math.dist(
            player.center,
            enemy["rect"].center
        )

        if distance < 90:
            enemy["hp"] -= sword_damage

            if enemy["hp"] <= 0:
                enemies.remove(enemy)
                player_xp += 25
                player_gold += random.randint(5, 15)
                kills += 1

                message = "Enemy defeated! +25 XP!"
                message_timer = 120

                spawn_enemy()

# MAIN LOOP
running = True

while running:

    clock.tick(60)

    screen.fill(GRASS)

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                if attack_cooldown <= 0 and not game_over:
                    attack()
                    attack_cooldown = 25

            if event.key == pygame.K_r and game_over:
                player_hp = max_hp
                game_over = False
                player.x = 480
                player.y = 330

    if not game_over:

        # MOVEMENT
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            player.y -= player_speed

        if keys[pygame.K_s]:
            player.y += player_speed

        if keys[pygame.K_a]:
            player.x -= player_speed

        if keys[pygame.K_d]:
            player.x += player_speed

        player.clamp_ip(screen.get_rect())

        # ENEMY MOVEMENT
        for enemy in enemies:

            rect = enemy["rect"]

            dx = player.centerx - rect.centerx
            dy = player.centery - rect.centery

            distance = math.hypot(dx, dy)

            if distance > 1:
                rect.x += int(dx / distance * enemy["speed"])
                rect.y += int(dy / distance * enemy["speed"])

            # ENEMY HEALTH BAR
            pygame.draw.rect(
                screen, RED,
                (rect.x, rect.y - 10, 35, 5)
            )

            pygame.draw.rect(
                screen, GREEN,
                (rect.x, rect.y - 10,
                 35 * max(0, enemy["hp"]) / enemy["max_hp"], 5)
            )

            # ENEMY DAMAGE
            if player.colliderect(rect):
                player_hp -= 0.15

        # LEVEL UP
        if player_xp >= player_level * 100:
            player_xp -= player_level * 100
            player_level += 1
            max_hp += 20
            player_hp = max_hp
            sword_damage += 5

            message = "LEVEL UP! Level " + str(player_level)
            message_timer = 180

        if attack_cooldown > 0:
            attack_cooldown -= 1

        if player_hp <= 0:
            player_hp = 0
            game_over = True

    # DRAW PLAYER
    if not game_over:
        pygame.draw.rect(screen, BLUE, player)

    # DRAW ENEMIES
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy["rect"])

    # PLAYER HEALTH
    pygame.draw.rect(screen, BLACK, (20, 20, 220, 25))
    pygame.draw.rect(
        screen, GREEN,
        (20, 20, 220 * player_hp / max_hp, 25)
    )

    draw_text("HP: " + str(int(player_hp)), 25, 48)
    draw_text("Level: " + str(player_level), 20, 80)
    draw_text("XP: " + str(player_xp), 20, 110)
    draw_text("Gold: " + str(player_gold), 20, 140)
    draw_text("Sword Damage: " + str(sword_damage), 20, 170)

    # QUEST
    pygame.draw.rect(screen, DARK, (WIDTH - 300, 20, 280, 105))

    draw_text("QUEST: Slime Hunter", WIDTH - 285, 30)
    draw_text(
        "Kills: " + str(kills) + "/" + str(quest_goal),
        WIDTH - 285, 65
    )

    if kills >= quest_goal:
        draw_text("QUEST COMPLETE!", WIDTH - 285, 135, GOLD)

    # MESSAGE
    if message_timer > 0 and not game_over:
        draw_text(message, 300, 30, GOLD)
        message_timer -= 1

    # CONTROLS
    draw_text("WASD: Move", 20, HEIGHT - 75)
    draw_text("SPACE: Attack", 20, HEIGHT - 45)

    # GAME OVER
    if game_over:
        overlay = big_font.render("YOU DIED!", True, RED)
        screen.blit(overlay, (400, 300))
        draw_text("Press R to restart", 400, 360)

    pygame.display.update()

pygame.quit()
