import pygame
import sys

# =========================
# Initialization
# =========================
pygame.init()
pygame.mixer.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ben's Game")

background_image = pygame.image.load("adventuretime.jpg").convert() 
font = pygame.font.SysFont("Arial", 36) # Create a font object
welcome_text = font.render("Welcome to Ben's Game!", True, (255, 255, 255))
print("Welcome to Ben's Game!")
screen.blit(background_image, (0, 0))
# =========================
# Load Assets
# =========================


new_size = (50, 50)

# Player 1
potato_img = pygame.image.load("Potato.png").convert()
potato_img.set_colorkey((255, 255, 255))
potato_img = pygame.transform.scale(potato_img, new_size)
potato_rect = potato_img.get_rect(topleft=(100, 100))
screen.blit(potato_img, (100, 100)) # load an image of potato to the display at the coordinates (100, 100)



# Bullet 1 
bullet_1_image = pygame.image.load("mashedpotatoes.jpg").convert()
bullet_1_image.set_colorkey((255, 255, 255))
bullet_1_image = pygame.transform.scale(bullet_1_image, (20, 20))


# =========================
# Game Variables
# =========================
x1, y1 = 0, 0
x2, y2 = 750, 550
speed = 5
bullet = potato_rect
bullets_speed = 10
last_shot_time1 = 0
shoot_delay = 500
potato_health = 10
mashed_potato_health = 10


# =========================
# Main Game Loop
# =========================
running = True
while running:
    clock = pygame.time.Clock()
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # =========================
    # Movement
    # =========================
    # Player 1 (WASD)
    if keys[pygame.K_w] and y1 > 0:
        y1 -= speed
    if keys[pygame.K_s] and y1 < SCREEN_HEIGHT - new_size[1]:
        y1 += speed
    if keys[pygame.K_a] and x1 > 0:
        x1 -= speed
    if keys[pygame.K_d] and x1 < SCREEN_WIDTH - new_size[0]:
        x1 += speed

    # Player 2 (Arrow Keys)
    if keys[pygame.K_UP] and y2 > 0:
        y2 -= speed
    if keys[pygame.K_DOWN] and y2 < SCREEN_HEIGHT - new_size[1]:
        y2 += speed
    if keys[pygame.K_LEFT] and x2 > 0:
        x2 -= speed
    if keys[pygame.K_RIGHT] and x2 < SCREEN_WIDTH - new_size[0]:
        x2 += speed

    # =========================
    # Shooting
    # =========================
    if keys[pygame.K_LSHIFT] and current_time - last_shot_time1 > shoot_delay:
        bullet.append([x1 + new_size[0] // 2 - 10, y1])
        last_shot_time1 = current_time

    if keys[pygame.K_RSHIFT] and current_time - last_shot_time2 > shoot_delay:
        bullet.append([x2 + new_size[0] // 2 - 10, y2])
        last_shot_time2 = current_time



        

    # =========================
    # Collision Rectangles
    # =========================
        potato_rect = potato_img.get_rect(topleft=(x1, y1))
       
    # Player collision
#
    # if potato_rect.colliderect(mashed_potato_rect):
    #     x1 -= speed
    #     y1 -= speed
    #     x2 += speed
    #     y2 += speed

    # Bullet collisions
        #bullet_rect = pygame.Rect(bullet[2], bullet[1], 20, 20)

        # if bullet_rect.colliderect(mashed_potato_rect): #if 
        #     mashed_potato_health -= 1
        #     print("Mashed potato hit! Health:", mashed_potato_health)
        #     bullets.remove(bullet)

        # elif bullet_rect.colliderect(potato_rect):
        #     print("Potato hit!")
        #     bullets.remove(bullet)

    pygame.display.flip()

print(bullets)

# =========================
# Load Assets
# =========================
background_image = pygame.image.load("adventuretime.jpg")

new_size = (50, 50)

# Player 1
potato_img = pygame.image.load("Potato.png").convert()
potato_img.set_colorkey((255, 255, 255))
potato_img = pygame.transform.scale(potato_img, new_size)

# Player 2
mashed_potato_img = pygame.image.load("mashedpotatoes.jpg").convert()
mashed_potato_img.set_colorkey((255, 255, 255))
mashed_potato_img = pygame.transform.scale(mashed_potato_img, new_size)

# Bullet
bullet_image = pygame.image.load("mashedpotatoes.jpg").convert()
bullet_image.set_colorkey((255, 255, 255))
bullet_image = pygame.transform.scale(bullet_image, (20, 20))

# =========================
# Music
# =========================
try:
    pygame.mixer.music.load("SpotiMate.io - The Evolution - Chau Sara.mp3")
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.5)
except pygame.error:
    print("Music file not found.")

    # =========================
    # Game Variables
    # =========================
    x1, y1 = 0, 0
    x2, y2 = 750, 550
    speed = 5

    bullets = [1]
    bullet_speed = 10

    last_shot_time1 = 0
    last_shot_time2 = 0
    shoot_delay = 500

    mashed_potato_health = 5

    # =========================
    # Collision Rectangles
    # =========================
    potato_rect = potato_img.get_rect(topleft=(x1, y1))
    mashed_potato_rect = mashed_potato_img.get_rect(topleft=(x2, y2))

    # Player collision
    if potato_rect.colliderect(mashed_potato_rect):
        x1 -= speed
        y1 -= speed
        x2 += speed
        y2 += speed


    # =========================
    # Drawing
    # =========================
    screen.blit(background_image, (0, 0))
    screen.blit(potato_img, (x1, y1))
    screen.blit(mashed_potato_img, (x2, y2))

    for bullet in bullets:
        screen.blit(bullet_image, bullet)


        
for event in pygame.event.get():
        if event.type == pygame.KEYDOWN: 
            if event.key ==pygame.K_ESCAPE:
                sys.exit()
                pygame.quit()
pygame.display.flip()
pygame.quit()
