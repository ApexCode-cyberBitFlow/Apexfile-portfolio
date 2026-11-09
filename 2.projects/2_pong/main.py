

import pygame
import sys
import status.single as single
import status.multi as multi

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

pygame.init()
screen = pygame.display.set_mode ((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Lord of pongs:)")


title_font = pygame.font.SysFont("arial", 80, bold = True)
menu_font = pygame.font.SysFont("arial", 40)
guide_font = pygame.font.SysFont("arial", 25)

clock = pygame.time.Clock()

def draw_menu(selected):
    screen.fill(BLACK)
    
    title = title_font.render("Lord of Pongs", True, WHITE)
    screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 120))
    
    col1 = WHITE if selected == 0 else GRAY
    col2 = WHITE if selected == 1 else GRAY
    
    vs_comp = menu_font.render("VS COMP", True , col1)
    vs_player = menu_font.render("VS PLAYER", True, col2)
    
    screen.blit(vs_comp, (SCREEN_WIDTH//2 - vs_comp.get_width()//2, 280))
    screen.blit(vs_player, (SCREEN_WIDTH//2 - vs_player.get_width()//2, 350))

    guide = guide_font.render("UP DOWN : Select ENTER : Start", True, WHITE)
    screen.blit(guide, (SCREEN_WIDTH//2 - guide.get_width()//2, 500))

    pygame.display.flip()


def main() :
    selected = 0
    while True:
        draw_menu(selected)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit
            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % 2
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % 2
                elif event.key == pygame.K_RETURN:
                    if selected == 0:
                        single.main()
                    else:
                        multi.main()
                    return
        clock.tick(60)
                    
                    
if __name__ == "__main__":
    main()