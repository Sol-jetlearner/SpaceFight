import pygame
import os
pygame.font.init()#to initialise the font
pygame.mixer.init()#too initialise the sound
WIDTH= 1000
HEIGHT= 750
win = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space Fight")
WHITE=(255,255,255)
BLACK=(0,0,0)
RED=(255,0,0)
YELLOW=(255,255,0)
BORDER= pygame.Rect(WIDTH//2-15,0,50,HEIGHT)
BULLET_HITSOUND=pygame.mixer.Sound("SpaceshipFight\effects+images\Grenade+1.mp3")
BULLET_FIRESOUND=pygame.mixer.Sound("SpaceshipFight\effects+images\Gun+Silencer.mp3")
HEALTH_FONT=pygame.font.SysFont("arial",50)
WINNER_FONT=pygame.font.SysFont("arial",100)

FPS=60#frames per second
VELOCITY=5
BULLET_VELOCITY=7
MAX_BULLETS=5
Spaceship_width=55
Spaceship_height=40
YELLOW_HIT=pygame.USEREVENT+1
RED_HIT=pygame.USEREVENT+2

yellow_spaceship_image=pygame.image.load("SpaceshipFight\effects+images\yellowship.png")
yellow_ship=pygame.transform.rotate(pygame.transform.scale(yellow_spaceship_image,(Spaceship_width,Spaceship_height)),90)

red_spaceship_image=pygame.image.load("SpaceshipFight\effects+images/redship.png")
red_ship=pygame.transform.rotate(pygame.transform.scale(yellow_spaceship_image,(Spaceship_width,Spaceship_height)),270)

bg_image=pygame.transform.scale(pygame.image.load("SpaceshipFight\effects+images/bg.png"),(WIDTH,HEIGHT))

def draw_window(red,yellow,red_bullets,yellow_bullets,red_health,yellow_health)
    win.blit((bg_image),(0,0))
    pygame.draw.rect(win,BLACK,BORDER)
    red_health_text = HEALTH_FONT.render("Health: "+str(red_health),1,WHITE)
    yellow_health_text = HEALTH_FONT.render("Health: "+str(red_health),1,WHITE)
    win.blit(red_health_text,(WIDTH-red_health_text.get_width()-10,10))
    win.blit(yellow_health_text,(10,10))

    win.blit((yellow_ship),(yellow.x,yellow.y))
    win.blit((red_ship),(red.x,red.y))
    
    for bullet in red_bullets:
        pygame.draw.rect(win,RED,bullet)
    for bullet in yellow_bullets:
        pygame.draw.rect(win,YELLOW,bullet)
    pygame.display.update()

def yellow_handle_movement():
    pass





def main():
    red=pygame.Rect(700,100,Spaceship_width,Spaceship_height)
    yellow=pygame.Rect(200,200,Spaceship_width,Spaceship_height)
    


if __name__ == "__main__":
    main()
