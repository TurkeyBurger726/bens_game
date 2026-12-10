import math
import sys
from pathlib import Path

import pygame

# =========================
# Initialization
# =========================
pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
screen_rect = screen.get_rect()
pygame.display.set_caption("Ben's Game")
clock = pygame.time.Clock()

# Find the folder this file is saved in, then use its "images" folder.
ASSET_DIR = Path(__file__).parent / "images"

PLAYER_SIZE = (50, 50)
BULLET_SIZE = (20, 20)

font = pygame.font.SysFont("Arial", 36)
small_font = pygame.font.SysFont("Arial", 24)
welcome_text = font.render("Welcome to Ben's Game!", True, (255, 255, 255))
print("Welcome to Ben's Game!")


# =========================
# Load Assets
# =========================
def load_image(filename, size):
    """Load an image from the images folder, make white see-through, and resize it."""
    image = pygame.image.load(ASSET_DIR / filename).convert()
    image.set_colorkey((255, 255, 255))
    return pygame.transform.scale(image, size)


background_image = pygame.image.load(ASSET_DIR / "adventuretime.jpg").convert()
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Player 1 = potato, Player 2 = mashed potatoes
potato_img = load_image("Potato.png", PLAYER_SIZE)
mashed_potato_img = load_image("mashedpotatoes.jpg", PLAYER_SIZE)

# Each player shoots their own kind of potato.
bullet1_image = load_image("Potato.png", BULLET_SIZE)
bullet2_image = load_image("mashedpotatoes.jpg", BULLET_SIZE)

# The rects hold each player's position AND size, which makes collisions easy.
potato_rect = potato_img.get_rect(topleft=(0, 0))
mashed_potato_rect = mashed_potato_img.get_rect(topleft=(750, 550))


# =========================
# Bullet class
# =========================
class Bullet:
    def __init__(self, x, y, speed, image, angle, damage):
        radians = math.radians(angle)
        self.velocity = pygame.Vector2(math.cos(radians), math.sin(radians)) * speed
        self.position = pygame.Vector2(x, y)
        self.damage = damage
        self.image = image
        self.rect = image.get_rect(center=(x, y))

    def update(self):
        self.position += self.velocity
        self.rect.center = round(self.position.x), round(self.position.y)


# =========================
# Game Variables
# =========================
speed = 5
bullet_speed = 7
shoot_delay = 500  # milliseconds between shots
rapid_fire_delay = 160
powerup_duration = 6000
aim_turn_speed = 3

bullets1 = []  # Player 1 (potato) bullets
bullets2 = []  # Player 2 (mashed potato) bullets

last_shot_time1 = 0
last_shot_time2 = 0

potato_health = 10
mashed_potato_health = 10
winner = None
aim_angles = [0.0, 180.0]
rapid_until = [0, 0]
damage_until = [0, 0]
POWERUP_LAYOUT = [
    (180, 120, "heal"), (400, 120, "rapid"), (620, 120, "damage"),
    (180, 285, "rapid"), (400, 285, "damage"), (620, 285, "heal"),
    (180, 450, "damage"), (400, 450, "heal"), (620, 450, "rapid"),
]
POWERUP_STYLES = {
    "heal": ((45, 190, 95), "+"),
    "rapid": ((50, 145, 230), "R"),
    "damage": ((225, 155, 35), "D"),
}


class PowerUp:
    def __init__(self, x, y, kind):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.kind = kind


def create_powerups():
    return [PowerUp(x, y, kind) for x, y, kind in POWERUP_LAYOUT]


powerups = create_powerups()


def restart_game():
    global potato_health, mashed_potato_health, winner
    global last_shot_time1, last_shot_time2

    potato_rect.topleft = (0, 0)
    mashed_potato_rect.topleft = (750, 550)
    bullets1.clear()
    bullets2.clear()
    potato_health = 10
    mashed_potato_health = 10
    winner = None
    last_shot_time1 = 0
    last_shot_time2 = 0
    aim_angles[:] = [0.0, 180.0]
    rapid_until[:] = [0, 0]
    damage_until[:] = [0, 0]
    powerups[:] = create_powerups()


# =========================
# Main Game Loop
# =========================
running = True
while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # the window's X button
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            restart_game()

    keys = pygame.key.get_pressed()  # state of all keyboard buttons

    if winner is None:
        if keys[pygame.K_q]:
            aim_angles[0] = (aim_angles[0] - aim_turn_speed) % 360
        if keys[pygame.K_e]:
            aim_angles[0] = (aim_angles[0] + aim_turn_speed) % 360
        if keys[pygame.K_u]:
            aim_angles[1] = (aim_angles[1] - aim_turn_speed) % 360
        if keys[pygame.K_o]:
            aim_angles[1] = (aim_angles[1] + aim_turn_speed) % 360

        # =========================
        # Movement
        # =========================
        # Remember where everyone was, so we can undo the move if they bump.
        old_potato = potato_rect.copy()
        old_mashed = mashed_potato_rect.copy()

        # Player 1: WASD
        if keys[pygame.K_w]:
            potato_rect.y -= speed
        if keys[pygame.K_s]:
            potato_rect.y += speed
        if keys[pygame.K_a]:
            potato_rect.x -= speed
        if keys[pygame.K_d]:
            potato_rect.x += speed

        # Player 2: arrow keys
        if keys[pygame.K_UP]:
            mashed_potato_rect.y -= speed
        if keys[pygame.K_DOWN]:
            mashed_potato_rect.y += speed
        if keys[pygame.K_LEFT]:
            mashed_potato_rect.x -= speed
        if keys[pygame.K_RIGHT]:
            mashed_potato_rect.x += speed

        # Keep both players inside the window.
        potato_rect.clamp_ip(screen_rect)
        mashed_potato_rect.clamp_ip(screen_rect)

        # The players can't walk through each other.
        if potato_rect.colliderect(mashed_potato_rect):
            potato_rect = old_potato
            mashed_potato_rect = old_mashed

        for powerup in powerups[:]:
            if potato_rect.colliderect(powerup.rect):
                player_index = 0
            elif mashed_potato_rect.colliderect(powerup.rect):
                player_index = 1
            else:
                continue

            if powerup.kind == "heal":
                if player_index == 0:
                    potato_health = min(10, potato_health + 2)
                else:
                    mashed_potato_health = min(10, mashed_potato_health + 2)
            elif powerup.kind == "rapid":
                rapid_until[player_index] = current_time + powerup_duration
            else:
                damage_until[player_index] = current_time + powerup_duration
            powerups.remove(powerup)

        # =========================
        # Shooting
        # =========================
        player1_delay = rapid_fire_delay if current_time < rapid_until[0] else shoot_delay
        player2_delay = rapid_fire_delay if current_time < rapid_until[1] else shoot_delay
        if keys[pygame.K_LSHIFT] and current_time - last_shot_time1 > player1_delay:
            radians = math.radians(aim_angles[0])
            x = potato_rect.centerx + math.cos(radians) * PLAYER_SIZE[0] // 2
            y = potato_rect.centery + math.sin(radians) * PLAYER_SIZE[1] // 2
            damage = 3 if current_time < damage_until[0] else 1
            bullets1.append(Bullet(x, y, bullet_speed, bullet1_image, aim_angles[0], damage))
            last_shot_time1 = current_time

        if keys[pygame.K_RSHIFT] and current_time - last_shot_time2 > player2_delay:
            radians = math.radians(aim_angles[1])
            x = mashed_potato_rect.centerx + math.cos(radians) * PLAYER_SIZE[0] // 2
            y = mashed_potato_rect.centery + math.sin(radians) * PLAYER_SIZE[1] // 2
            damage = 3 if current_time < damage_until[1] else 1
            bullets2.append(Bullet(x, y, bullet_speed, bullet2_image, aim_angles[1], damage))
            last_shot_time2 = current_time

        # =========================
        # Update Bullets + Collisions
        # =========================
        # Loop over a COPY ([:]) so removing a bullet doesn't skip the next one.
        for b in bullets1[:]:
            b.update()
            if not screen_rect.colliderect(b.rect):
                bullets1.remove(b)
            elif b.rect.colliderect(mashed_potato_rect):
                mashed_potato_health -= b.damage
                bullets1.remove(b)

        for b in bullets2[:]:
            b.update()
            if not screen_rect.colliderect(b.rect):
                bullets2.remove(b)
            elif b.rect.colliderect(potato_rect):
                potato_health -= b.damage
                bullets2.remove(b)

        if potato_health <= 0:
            winner = "Mashed Potato wins!"
        elif mashed_potato_health <= 0:
            winner = "Potato wins!"

    # =========================
    # Drawing
    # =========================
    screen.blit(background_image, (0, 0))
    screen.blit(potato_img, potato_rect)
    screen.blit(mashed_potato_img, mashed_potato_rect)

    for player_rect, angle, color in (
        (potato_rect, aim_angles[0], (255, 245, 120)),
        (mashed_potato_rect, aim_angles[1], (120, 230, 255)),
    ):
        radians = math.radians(angle)
        end = (player_rect.centerx + int(math.cos(radians) * 42),
               player_rect.centery + int(math.sin(radians) * 42))
        pygame.draw.line(screen, color, player_rect.center, end, 3)

    for powerup in powerups:
        color, symbol = POWERUP_STYLES[powerup.kind]
        pygame.draw.circle(screen, color, powerup.rect.center, 15)
        symbol_image = small_font.render(symbol, True, (255, 255, 255))
        screen.blit(symbol_image, symbol_image.get_rect(center=powerup.rect.center))

    for b in bullets1:
        screen.blit(b.image, b.rect)
    for b in bullets2:
        screen.blit(b.image, b.rect)

    # Health read-outs
    screen.blit(small_font.render(f"Potato: {potato_health}", True, (255, 255, 255)), (10, 10))
    health2 = small_font.render(f"Mashed Potato: {mashed_potato_health}", True, (255, 255, 255))
    screen.blit(health2, (SCREEN_WIDTH - health2.get_width() - 10, 10))
    controls = pygame.font.SysFont("Arial", 18).render(
        "Aim Q/E: Potato   Aim U/O: Mashed Potato   + Heal   R Rapid Fire   D Damage",
        True, (255, 255, 255))
    screen.blit(controls, controls.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 15)))

    # Show the welcome message for the first 2 seconds.
    if current_time < 2000:
        screen.blit(welcome_text, welcome_text.get_rect(center=(SCREEN_WIDTH // 2, 60)))

    if winner:
        win_text = font.render(winner, True, (255, 255, 0))
        screen.blit(win_text, win_text.get_rect(center=screen_rect.center))
        esc_text = small_font.render("Press ESC to quit", True, (255, 255, 255))
        screen.blit(esc_text, esc_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 45)))

    pygame.display.flip()

pygame.quit()
sys.exit()
