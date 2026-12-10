import pygame
import sys
from pathlib import Path

# Find the folder where this file is saved, then open its images folder.
ASSET_DIR = Path(__file__).parent / "images"

# =========================
# Initialization
# =========================
pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
# Fixed-size window: the game logic uses SCREEN_WIDTH/HEIGHT, so resizing would break it.
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ben's Game")

# Scale the background so it always fills the window.
background_image = pygame.image.load(ASSET_DIR / "adventuretime.jpg").convert()
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

font = pygame.font.SysFont("Arial", 36)
big_font = pygame.font.SysFont("Arial", 64)
small_font = pygame.font.SysFont("Arial", 28)
print("Welcome to Ben's Game!")

# =========================
# Load Assets
# =========================
new_size = (50, 50)
BULLET_SIZE = (20, 20)


def load_sprite(filename, size):
    """Load an image, make white transparent, and scale it."""
    img = pygame.image.load(ASSET_DIR / filename).convert()
    img.set_colorkey((255, 255, 255))
    return pygame.transform.scale(img, size)


# Player 1 (potato) and Player 2 (mashed potatoes)
potato_img = load_sprite("Potato.png", new_size)
mashed_potato_img = load_sprite("mashedpotatoes.jpg", new_size)

# Bullets
bullet1_image = pygame.transform.scale(potato_img, BULLET_SIZE)
bullet2_image = load_sprite("mashedpotatoes.jpg", BULLET_SIZE)

# =========================
# Game Variables
# =========================
speed = 5
bullet_speed = 7
shoot_delay = 500  # milliseconds between shots
START_HEALTH = 10


def reset_game():
    """Return a fresh set of game variables."""
    return {
        "x1": 0, "y1": 0,
        "x2": SCREEN_WIDTH - new_size[0], "y2": SCREEN_HEIGHT - new_size[1],
        "bullets1": [],  # each bullet is an [x, y] pair
        "bullets2": [],
        "last_shot1": 0, "last_shot2": 0,
        "health1": START_HEALTH, "health2": START_HEALTH,
    }


state = reset_game()
game_over = False
winner_text = ""

clock = pygame.time.Clock()

# =========================
# Main Game Loop
# =========================
running = True
while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_r and game_over:
                state = reset_game()
                game_over = False

    keys = pygame.key.get_pressed()

    if not game_over:
        s = state  # short alias

        # Remember positions so we can undo the move if the players collide.
        old1 = (s["x1"], s["y1"])
        old2 = (s["x2"], s["y2"])

        # --- Movement: Player 1 (WASD) ---
        if keys[pygame.K_w] and s["y1"] > 0:
            s["y1"] -= speed
        if keys[pygame.K_s] and s["y1"] < SCREEN_HEIGHT - new_size[1]:
            s["y1"] += speed
        if keys[pygame.K_a] and s["x1"] > 0:
            s["x1"] -= speed
        if keys[pygame.K_d] and s["x1"] < SCREEN_WIDTH - new_size[0]:
            s["x1"] += speed

        # --- Movement: Player 2 (arrow keys) ---
        if keys[pygame.K_UP] and s["y2"] > 0:
            s["y2"] -= speed
        if keys[pygame.K_DOWN] and s["y2"] < SCREEN_HEIGHT - new_size[1]:
            s["y2"] += speed
        if keys[pygame.K_LEFT] and s["x2"] > 0:
            s["x2"] -= speed
        if keys[pygame.K_RIGHT] and s["x2"] < SCREEN_WIDTH - new_size[0]:
            s["x2"] += speed

        player1_rect = potato_img.get_rect(topleft=(s["x1"], s["y1"]))
        player2_rect = mashed_potato_img.get_rect(topleft=(s["x2"], s["y2"]))

        # Players can't overlap: if they collide, undo both moves.
        if player1_rect.colliderect(player2_rect):
            s["x1"], s["y1"] = old1
            s["x2"], s["y2"] = old2
            player1_rect.topleft = old1
            player2_rect.topleft = old2

        # --- Shooting ---
        if keys[pygame.K_LSHIFT] and current_time - s["last_shot1"] > shoot_delay:
            s["bullets1"].append([s["x1"] + new_size[0], s["y1"] + (new_size[1] - BULLET_SIZE[1]) // 2])
            s["last_shot1"] = current_time

        if keys[pygame.K_RSHIFT] and current_time - s["last_shot2"] > shoot_delay:
            s["bullets2"].append([s["x2"] - BULLET_SIZE[0], s["y2"] + (new_size[1] - BULLET_SIZE[1]) // 2])
            s["last_shot2"] = current_time

        # --- Update bullets ---
        for bullet in s["bullets1"][:]:
            bullet[0] += bullet_speed
            if bullet1_image.get_rect(topleft=bullet).colliderect(player2_rect):
                s["health2"] -= 1
                s["bullets1"].remove(bullet)
            elif bullet[0] > SCREEN_WIDTH:
                s["bullets1"].remove(bullet)

        for bullet in s["bullets2"][:]:
            bullet[0] -= bullet_speed
            if bullet2_image.get_rect(topleft=bullet).colliderect(player1_rect):
                s["health1"] -= 1
                s["bullets2"].remove(bullet)
            elif bullet[0] + BULLET_SIZE[0] < 0:
                s["bullets2"].remove(bullet)

        # --- Win check ---
        if s["health1"] <= 0 or s["health2"] <= 0:
            game_over = True
            if s["health1"] <= 0 and s["health2"] <= 0:
                winner_text = "It's a tie!"
            elif s["health2"] <= 0:
                winner_text = "Player 1 (Potato) wins!"
            else:
                winner_text = "Player 2 (Mashed Potato) wins!"

    # =========================
    # Drawing
    # =========================
    screen.blit(background_image, (0, 0))
    screen.blit(potato_img, (state["x1"], state["y1"]))
    screen.blit(mashed_potato_img, (state["x2"], state["y2"]))

    for bullet in state["bullets1"]:
        screen.blit(bullet1_image, bullet)
    for bullet in state["bullets2"]:
        screen.blit(bullet2_image, bullet)

    screen.blit(font.render(f"P1: {max(state['health1'], 0)}", True, (255, 255, 255)), (10, 10))
    screen.blit(font.render(f"P2: {max(state['health2'], 0)}", True, (255, 255, 255)), (SCREEN_WIDTH - 120, 10))

    if game_over:
        title = big_font.render(winner_text, True, (255, 255, 0))
        hint = small_font.render("Press R to play again or ESC to quit", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30)))
        screen.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)))

    pygame.display.flip()

pygame.quit()
sys.exit()
