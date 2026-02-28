import pygame
import time
pygame.init()
Health1 = 10
Health2 = 10
max_b = 4
r_b = []
o_b = []

Screen = pygame.display.set_mode((1000,500))
pygame.display.set_caption("1v1 Sim")
pygame.display.update()

R3 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/R3.webp")

R3 = pygame.transform.scale(R3,(1000,500))
R4 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/R6.png")
R4 = pygame.transform.scale(R4,(60,40))
R4 = pygame.transform.rotate(R4,90)
R6 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/R6.png")
R6 = pygame.transform.scale(R6,(60,40))
R6 = pygame.transform.rotate(R6,270)

WS = 100
HS = 60


def img_add(R,O):
    Screen.blit(R3,(0,0))
    pygame.draw.rect(Screen,"black",(500,0,20,500))
    Screen.blit(R4,(R.x,R.y))
    Screen.blit(R6,(O.x,O.y))
    font = pygame.font.SysFont("Times New Roman", 35)
    txt = font.render("Health:{}".format(Health1),True,"red")
    Screen.blit(txt,(50,50))
    txt = font.render("Health:{}".format(Health2),True,"red")
    Screen.blit(txt,(550,50))
    for i in r_b:
        pygame.draw.rect(Screen,"red",i)
    pygame.display.update()


R = pygame.Rect(750,250,WS,HS)


O = pygame.Rect(250,250,WS,HS)

def move_red(keys,R):
    if keys[pygame.K_LEFT] and R.x >= 510:
        R.x = R.x - 1
    if keys[pygame.K_RIGHT] and R.x <= 960:
        R.x = R.x + 1
    if keys[pygame.K_UP] and R.y >= 0:
        R.y = R.y - 1
    if keys[pygame.K_DOWN] and R.y <=480:
        R.y = R.y + 1

def move_orange(keys,O):
    if keys[pygame.K_a] and O.x >= 15:
        O.x = O.x - 1
    if keys[pygame.K_d] and O.x <= 470:
        O.x = O.x + 1
    if keys[pygame.K_w] and O.y >= 0:
        O.y = O.y - 1
    if keys[pygame.K_s] and O.y <=480:
        O.y = O.y + 1



























































































































































while(1):
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_SLASH:
                if len(r_b) < max_b:
                    sb = pygame.Rect(R.x,R.y,10,5)
                    r_b.append(sb)
                
        
    img_add(R,O)
    keys = pygame.key.get_pressed()
    pygame.display.update()
    move_red(keys,R)
    move_orange(keys,O)
