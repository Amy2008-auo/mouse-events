import pygame, random
pygame.init()
W,H=600,600
screen=pygame.display.set_mode((W,H))


class Rect:
    def __init__(self,x,y,w,h,c):
        self.xp=x
        self.yp=y
        self.w=w
        self.h=h
        self.c=c
        self.dim=(self.xp,self.yp,self.w,self.h)

    def draw(self):
        pygame.draw.rect(screen,self.c,self.dim)

    def grow(self,m):
        self.w+=m
        self.h+=m
        pygame.draw.rect(screen,self.c,(self.xp,self.yp,self.w,self.h))

colors=["purple", "red", "blue", "white", "yellow"]
shapes=[]
while 1:
    for e in pygame.event.get():
        print(e)
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.MOUSEBUTTONDOWN:
            shapes.append(Rect(300,300,100,50,random.choice(colors)))
            for i in shapes:
                i.draw()
            pygame.display.update()
        if e.type==pygame.MOUSEBUTTONUP:
            for i in shapes:
                i.grow(10)
            pygame.display.update()
        if e.type==pygame.MOUSEMOTION:
            print(pygame.mouse.get_pos())
            #x,y=pygame.mouse.get_pos()
            x,y=e.pos
            r=Rect(x,y,10,10,random.choice(colors))
            r.draw()
            pygame.display.update()




        

