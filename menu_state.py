import pygame
import sys

#SETUP
pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Atlas Rising")

# Colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (200, 50, 50)
BLUE  = (50, 100, 200)
GREY  = (180, 180, 180)
DARK  = (20, 20, 40)

# Fonts
title_font  = pygame.font.SysFont(None, 80)
button_font = pygame.font.SysFont(None, 45)
small_font  = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

#BUTTON HELPER
def draw_button(surface, text, x, y, width, height, colour, text_colour):
    button_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, colour, button_rect, border_radius=10)
    text_surface = button_font.render(text, True, text_colour)
    text_rect = text_surface.get_rect(center=button_rect.center)
    surface.blit(text_surface, text_rect)
    return button_rect

#MENU STATE
def menu_state():
    play_btn = pygame.Rect(300, 340, 200, 65)
    quit_btn = pygame.Rect(300, 430, 200, 65)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if play_btn.collidepoint(mouse_pos):
                    return "play"
                if quit_btn.collidepoint(mouse_pos):
                    pygame.quit()
                    sys.exit()

        # Draw background
        screen.fill(DARK)

        # Draw title
        title_surface = title_font.render("Atlas Rising", True, WHITE)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 160))
        screen.blit(title_surface, title_rect)

        # Draw subtitle
        sub_surface = small_font.render("Answer correctly to launch your rocket!", True, GREY)
        sub_rect = sub_surface.get_rect(center=(SCREEN_WIDTH // 2, 250))
        screen.blit(sub_surface, sub_rect)

        # Draw buttons
        play_btn = draw_button(screen, "PLAY", 300, 340, 200, 65, BLUE, WHITE)
        quit_btn = draw_button(screen, "QUIT", 300, 430, 200, 65, RED, WHITE)

        pygame.display.flip()
        clock.tick(60)

# --- MAIN ---
state = "menu"

while True:
    if state == "menu":
        result = menu_state()
        if result == "play":
            state = "play"

    elif state == "play":
        pass  
