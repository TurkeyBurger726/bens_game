import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen setup
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Ben's Game")
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)

# Load images
try:
    ducky_img = pygame.image.load("ducky.jpg").convert()  # Updated file name
    ducky_img.set_colorkey((255, 255, 255))  # Makes white transparent
    new_size = (50, 50)
    ducky_img = pygame.transform.scale(ducky_img, new_size)

    mashed_potato_img = pygame.image.load("Mashed potatomc.jpg").convert()
    mashed_potato_img.set_colorkey((255, 255, 255))  # Makes white transparent
    mashed_potato_img = pygame.transform.scale(mashed_potato_img, new_size)

    background_image = pygame.image.load("adventure-time-ty-3840x2160.jpg").convert()
    background_image = pygame.transform.scale(background_image, (800, 600))

    bullet_image = pygame.image.load("mashedpoto.png").convert()
    bullet_image.set_colorkey((255, 255, 255))  # Makes white transparent
    bullet_image = pygame.transform.scale(bullet_image, (20, 20))  # Resize if needed
except pygame.error as e:
    print(f"Error loading images: {e}")
    pygame.quit()
    sys.exit()

# Initial positions of the characters
x1, y1 = 0, 0  # Position for ducky_img
x2, y2 = 750, 0  # Position for mashed_potato_img
speed = 5  # Speed of movement

# Bullet settings
bullets = []
bullet_speed = -7  # Negative speed to move bullets upward
last_shot_time = 0  # To control shooting rate
shoot_delay = 300  # Delay between shots in milliseconds

# Function to handle shooting
def handle_shooting():
    for bullet in bullets[:]:  # Iterate over a copy of the list to avoid modification issues
        bullet[1] += bullet_speed
        if bullet[1] < 0:  # Remove bullets that go off-screen
            bullets.remove(bullet)

# Initialize mixer and load music
pygame.mixer.init()
try:
    pygame.mixer.music.load("SpotifyMate.com - Oh Potato Dog - Parry Gripp.mp3")  # Load background music
    pygame.mixer.music.play(-1)  # Play the music in a loop
    pygame.mixer.music.set_volume(0.5)  # Set volume (0.0 to 1.0)
except pygame.error as e:
    print(f"Error loading music: {e}")

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update keys
    keys = pygame.key.get_pressed()

    # Movement controls for characters
    if keys[pygame.K_w] and y1 > 0:  # Move ducky up
        y1 -= speed
    if keys[pygame.K_s] and y1 < 600 - new_size[1]:  # Move ducky down
        y1 += speed
    if keys[pygame.K_a] and x1 > 0:  # Move ducky left
        x1 -= speed
    if keys[pygame.K_d] and x1 < 800 - new_size[0]:  # Move ducky right
        x1 += speed

    if keys[pygame.K_UP] and y2 > 0:  # Move mashed potato up
        y2 -= speed
    if keys[pygame.K_DOWN] and y2 < 600 - new_size[1]:  # Move mashed potato down
        y2 += speed
    if keys[pygame.K_LEFT] and x2 > 0:  # Move mashed potato left
        x2 -= speed
    if keys[pygame.K_RIGHT] and x2 < 800 - new_size[0]:  # Move mashed potato right
        x2 += speed

    # Shooting mechanic with delay
    current_time = pygame.time.get_ticks()
    if keys[pygame.K_LSHIFT] and current_time - last_shot_time > shoot_delay:
        bullets.append([x1 + new_size[0] // 2 - 10, y1])  # Adjust position as needed
        last_shot_time = current_time

    if keys[pygame.K_RSHIFT] and current_time - last_shot_time > shoot_delay:
        bullets.append([x2 + new_size[0] // 2 - 10, y2])  # Adjust position as needed
        last_shot_time = current_time

    # Handle shooting
    handle_shooting()

    # Draw everything
    screen.blit(background_image, (0, 0))  # Draw the background
    screen.blit(ducky_img, (x1, y1))  # Draw the first character (ducky)
    screen.blit(mashed_potato_img, (x2, y2))  # Draw the second character

    # Draw bullets
    for bullet in bullets:
        screen.blit(bullet_image, bullet)  # Draw the bullet image

    # Update the display
    pygame.display.flip()
    clock.tick(60)  # Limit to 60 frames per second

pygame.quit()
