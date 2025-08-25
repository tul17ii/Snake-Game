import pygame
import random

pygame.init()

# Define colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (213, 50, 80)
navy_blue = (0, 0, 128)
yellow = (255, 255, 0)
green = (0, 255, 0)

# Window size
width = 600
height = 400

# Initialize the screen
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Snake Game with Border')

# Snake and food settings
snake_block = 23  
food_block = 20  
clock = pygame.time.Clock()

# Font
font_style = pygame.font.SysFont("bahnschrift", 17)
score_font = pygame.font.SysFont("bahnschrift", 17)

# Food color cycle
food_colors = [red, navy_blue, yellow]
food_color_index = 0

# Function to display score and level
def display_score(score, level):
    # Draw background for the score and level display
    border_rect = pygame.Rect(10, 10, 140, 40) 
    pygame.draw.rect(screen, white, border_rect)  
    inner_rect = border_rect.inflate(-4, -4)  
    pygame.draw.rect(screen, black, inner_rect)  
    
    # Render score and level
    value = score_font.render(f"Score: {score}  Level: {level}", True, white)
    screen.blit(value, [14, 14])  

# Function to draw the snake with rounded blocks
def snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(screen, green, [x[0], x[1], snake_block, snake_block], border_radius=8)  # Rounded rectangle

# Function to display messages
def message(msg, color):
    mesg = font_style.render(msg, True, color)
    screen.blit(mesg, [width / 6, height / 3])

# Main game loop
def game_loop():
    global food_color_index  #to keep track of the food color
    game_over = False
    game_close = False

    x = width / 2
    y = height / 2
    x_change = 0
    y_change = 0

    snake_list = []
    length_of_snake = 1
    score = 0
    level = 1
    snake_speed = 10

    # Food position
    food_x = round(random.randrange(25, width - 25, 25))
    food_y = round(random.randrange(25, height - 25, 25))

    while not game_over:
        while game_close:
            screen.fill(black)
            message("You Lost! Press C to Play Again or Q to Quit", red)
            display_score(score, level)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0
                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0
                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0
                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        if x >= width - 25 or x < 25 or y >= height - 25 or y < 25:
            game_close = True
        x += x_change
        y += y_change

        # Draw black background and smaller white border
        screen.fill(black)
        pygame.draw.rect(screen, white, [0, 0, width, height], 15)  

        # Draw food with the current color
        pygame.draw.rect(screen, food_colors[food_color_index], [food_x, food_y, food_block, food_block])


        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        snake(snake_block, snake_list)
        display_score(score, level)

        pygame.display.update()

        # Collision detection with food
        if x < food_x + food_block and x + snake_block > food_x and y < food_y + food_block and y + snake_block > food_y:
            # Correct collision detection to handle the snake's size and food's size
            food_x = round(random.randrange(25, width - 25, 25))
            food_y = round(random.randrange(25, height - 25, 25))
            length_of_snake += 1
            score += 1

            # Cycle food color
            food_color_index = (food_color_index + 1) % len(food_colors)

            # Level progression and snake speed control
            if score % 5 == 0:  # Increase level every 5 points
                level += 1
                # Set a reasonable max snake speed
                snake_speed = min(snake_speed + 2, 25)  # Limit speed to 25

        clock.tick(snake_speed)

    pygame.quit()
    quit()

game_loop()