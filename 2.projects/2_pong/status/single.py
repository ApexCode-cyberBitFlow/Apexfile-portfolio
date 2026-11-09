import pygame
import sys


# 1. 사용되는 변수 정의
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
BALL_SIZE = 15

PADDLE_SPEED_MAX = 7
WIN_SCORE = 10

# 2. 파이게임 초기화 및 화면 설정

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Lord of pongs:)")
font = pygame.font.SysFont("arial", 40)
clock = pygame.time.Clock()



# 3. 게임 오브젝트 추가
# --Padle 추가 

player_paddle = pygame.Rect(50, SCREEN_HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
computer_paddle = pygame.Rect(SCREEN_WIDTH - 50 - PADDLE_WIDTH, SCREEN_HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
player_speed = 0
computer_speed = 3

# - Ball 추가
ball = pygame.Rect(SCREEN_WIDTH//2 - BALL_SIZE//2, SCREEN_HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)
ball_speed_x = 5
ball_speed_y = 5


player_score = 0
computer_score = 0

def reset_pong() :
    global player_speed, computer_speed, ball_speed_x, ball_speed_y
    
    
    player_paddle.x = 50
    player_paddle.y = SCREEN_HEIGHT//2 - PADDLE_HEIGHT//2
    player_speed = 0
    computer_paddle.x = SCREEN_WIDTH - 50 - PADDLE_WIDTH
    computer_paddle.y =  SCREEN_HEIGHT//2 - PADDLE_HEIGHT//2
    computer_speed = 3
    
    
    ball.center = (SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
    ball_speed_y = 5
    ball_speed_x = ball_speed_x * -1


def main():
     global player_speed, computer_speed, ball_speed_x, ball_speed_y
     global player_score, computer_score
     
     while True :
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                 pygame.quit()
                 sys.exit()
                 
                 
             if event.type == pygame.KEYDOWN :
                 if event.key == pygame.K_w :
                    player_speed = -PADDLE_SPEED_MAX
                 if event.key == pygame.K_s :
                     player_speed = PADDLE_SPEED_MAX
                     
             if event.type == pygame.KEYUP:
                 if event.key in (pygame.K_w, pygame.K_s) :
                     player_speed = 0                
                     
        player_paddle.y = player_paddle.y + player_speed
        if player_paddle.top < 0 :
            player_paddle.top = 0
        if player_paddle.bottom > SCREEN_HEIGHT :
            player_paddle.bottom = SCREEN_HEIGHT
            
            
        if computer_paddle.centery < ball.y :
            computer_paddle.y = computer_paddle.y + computer_speed
        elif computer_paddle.centery > ball.y :
            computer_paddle.y = computer_paddle.y - computer_speed
            
        if computer_paddle.top < 0 :
            computer_paddle.top = 0
        if computer_paddle.bottom > SCREEN_HEIGHT:
            computer_paddle.bottom = SCREEN_HEIGHT
            
        ball.x = ball.x + ball_speed_x
        ball.y = ball.y + ball_speed_y
        
        if ball.top <= 0 or ball.bottom >= SCREEN_HEIGHT :
            ball_speed_y = ball_speed_y * -1
            
            
            
        if ball.colliderect(player_paddle) or ball.colliderect(computer_paddle) :
            ball_speed_x = ball_speed_x * -1
            
            if ball.colliderect(player_paddle) :
                ball.x = ball.x + 2
            else:
                ball.x = ball.x - 2
                
                
        if ball.left <= 0:
            computer_score = computer_score + 1
            reset_pong()
        if ball.right >= SCREEN_WIDTH:
            player_score = player_score + 1
            reset_pong()
        winner = None
        
        if player_score >= WIN_SCORE :
            winner = "Player Winssssss!!:)"
        if computer_score >= WIN_SCORE :
            winner = "Computer Winssssss!!:("    
        if winner :
            screen.fill(BLACK) 
            
            win_font=pygame.font.SysFont("arial", 60)
            win_text = win_font.render(winner, True, WHITE)
            
            text_rect = win_text.get_rect(center = (SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
            screen.blit(win_text, text_rect)
            pygame.display.flip()
            pygame.time.delay(3000)
            break
        
        
        else:      
            screen.fill(BLACK)
            pygame.draw.aaline(screen,WHITE,(SCREEN_WIDTH//2, 0 ), (SCREEN_WIDTH//2, SCREEN_HEIGHT))
            pygame.draw.rect(screen, WHITE, player_paddle)
            pygame.draw.rect(screen, WHITE, computer_paddle)
            pygame.draw.ellipse(screen, WHITE, ball) 
            
            
            player_text = font.render(str(player_score), True, WHITE)
            computer_text = font.render(str(computer_score), True, WHITE)
            screen.blit(player_text, (SCREEN_WIDTH//2 - 50, 20))
            screen.blit(computer_text, (SCREEN_WIDTH//2 + 30, 20))
        
        pygame.display.flip()
        clock.tick(60)
     pygame.quit()
     sys.exit()
        
if __name__ == "__main__" :
    main()