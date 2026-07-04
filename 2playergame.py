import pygame,time
pygame.init()
W,H=1920,1080
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Rocket Race")
space=pygame.image.load("space.png")
space=pygame.transform.scale(space,(W,H))
bg=pygame.transform.scale(pygame.image.load("bg.png"),(2300,1500))
ironman=pygame.transform.scale(pygame.image.load("ironman.png"),(200,200))
soldier=pygame.transform.scale(pygame.image.load("soldier.png"),(200,200))
ironman=pygame.transform.flip(ironman,True,False)
border=pygame.Rect(W/2-10,0,20,H)
bullet=pygame.image.load("bullet.png")
sbullet=pygame.transform.rotate(bullet,-135)
ibullet=pygame.transform.rotate(bullet,45)
sbullet=pygame.transform.scale(sbullet, (80,30))
ibullet=pygame.transform.scale(ibullet, (80,30))
healthfont=pygame.font.SysFont("comic",30)
gamesate="start"
def handlemovement(green,blue,keys):
    if keys[pygame.K_w] and green.y>0:
        green.y-=10
    if keys[pygame.K_s] and green.y<H-green.height:
        green.y+=10
    if keys[pygame.K_a] and green.x>0:
        green.x-=10
    if keys[pygame.K_d] and green.x<border.x-green.width:
        green.x+=10
    if keys[pygame.K_UP] and blue.y>0:
        blue.y-=10
    if keys[pygame.K_DOWN] and blue.y<H-blue.height :
        blue.y+=10
    if keys[pygame.K_LEFT]and blue.x>border.x+border.width:
        blue.x-=10
    if keys[pygame.K_RIGHT] and blue.x<W-blue.width:
        blue.x+=10


def handlebullet(green,blue,sbullets,ibullets,ihealth,shealth):
    for i in sbullets:
        i.x=i.x+10 
        if i.x >W:
            sbullets.remove(i)
        if i.colliderect(blue):
            sbullets.remove(i)
            ihealth-=1
    for i in ibullets:
        i.x=i.x-10
        if i.x<0:
            ibullets.remove(i)
        if i.colliderect(green):
            ibullets.remove(i)
            shealth-=1
            continue
        for j in sbullets:
            if i.colliderect(j):
                sbullets.remove(j)
                ibullets.remove(i)
    return (ihealth,shealth)


def draw(green,blue,sbullets,ibullets,ihealth,shealth):
    screen.blit(space,(0,0))
    screen.blit(bg,(-100,-100))
    # pygame.draw.rect(screen,"green",green)
    # pygame.draw.rect(screen,"blue",blue)
    screen.blit(ironman,(blue.x-30,blue.y))
    screen.blit(soldier,(green.x-30,green.y))
    pygame.draw.rect(screen,"black",border)
    if gamesate=="start":
        text1=healthfont.render("press SPACE to start the game ",False,"White")
        text2=healthfont.render("Use W,S,D,A to use the SOLDIER",False,"White")
        text3=healthfont.render("use Arrow Keys to move the IRONMAN",False,"White")
        text4=healthfont.render("SOLDIER shoots with LEFT SHIFT Key ",False,"White")
        text5=healthfont.render("IRONMAN shoots with RIGHT SHIFT Key ",False,"White")
        text6=healthfont.render("If you get hit by a BULLET you lose one HEALTH POINT",False,"White")
        text7=healthfont.render("When you lose all of your Health you lose the GAME ",False,"White")
        message=[text1,text2,text3,text4,text5,text6,text7]
        n=100
        for i in message:
            screen.blit(i,(W/3,H/4+n))
            n+=100
    elif gamesate=="play":
        for i in sbullets:
            screen.blit(sbullet,(i.x,i.y))
        for i in ibullets:
            screen.blit(ibullet,(i.x,i.y))
        stext=healthfont.render(f"health={shealth}",False,"white")
        itext=healthfont.render(f"health={ihealth}",False,"white")
        screen.blit(stext,(50,50))
        screen.blit(itext,(W-150,150))
    else:
        pass
    pygame.display.update()

def main():
    global gamesate
    green=pygame.Rect(300,H/2,150,200)
    blue=pygame.Rect(W-400,H/2,150,200)
    sbullets=[]
    ibullets=[]
    ihealth=10
    shealth=10
    winner=None
    while True:
        draw(green,blue,sbullets,ibullets,ihealth,shealth)
        
        for e in pygame.event.get():
        # print(e)
            if e.type==pygame.QUIT:
                pygame.quit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_LSHIFT and gamesate=="play":
                    b=pygame.Rect(green.x-50+green.width,green.y+green.height//2,80,30)
                    sbullets.append(b)
                if e.key==pygame.K_RSHIFT and gamesate=="play":
                    b=pygame.Rect(blue.x-50,blue.y+blue.height//2,80,30)
                    ibullets.append(b)
                if e.key == pygame.K_SPACE and gamesate!="play":
                    gamesate="play"
        if gamesate=="play":
            if ihealth==0:
                winner="soldier wins"
                print(winner)
            if shealth==0:
                winner="ironman wins" 
                print(winner)
            if winner:
                gamesate="end"
            ihealth,shealth=handlebullet(green,blue,sbullets,ibullets,ihealth,shealth)
            keys=pygame.key.get_pressed()
            handlemovement(green,blue,keys)

main()