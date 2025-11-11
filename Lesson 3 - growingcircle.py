import pygame

pygame.init()

#WIDTH = 600
#HEIGHT = 600
screen = pygame.display.set_mode([600,600])

red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)
white = (255,255,255)
yellow = (255,255,0)
black = (0,0,0)
screen.fill(white)


class myCircle():
    def _init_(self , color , pos ,rad , wid=0):
        self.color = color
        self.pos = pos
        self.rad = rad
        self.wid = wid
        self.scrn = screen

    def draw(self):
        
        self.circle = pygame.draw.circle(self.color ,self.pos ,self.rad ,self.wid ,self.scrn)

    

#position = (300,300)
#radius = 50
#wid = 0
blueCircle = myCircle(blue, (300,300) , 25 , 0)


while 1:
    for event in pygame.event.get():
        if(event.type == pygame.MOUSEBUTTONDOWN):
            blueCircle.draw()
            pygame.display.update()








