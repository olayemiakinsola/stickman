from tkinter import *
import random
import time

class Game:
    def  __init__(self):
        self.y = Tk()
        self.y.title('Mr Stickman Races for the Exit')
        self.y.resizable(0,0)
        self.y.wm_attributes('-topmost',1)
        self.j = Canvas(self.y,width = 500,height = 500,highlightthickness=0)
        self.j.pack()
        self.y.update()
        self.j_width=500
        self.j_height=500
        self.f=PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/background.gif')
        w = self.f.width()
        h = self.f.height()
        for x in range(0,5):
            for y in range(0,5):
                self.j.create_image(x*w,y*h,image=self.f,anchor='nw')
        self.sprites=[]
        self.running=True    

        #When Mr. Stick Man reaches the door, display large text “YOU WIN!” on the screen.
        self.game_over_text=self.j.create_text(250,250,text='YOU WIN',state='hidden')

    def mainloop(self):
        while 1:
            if self.running == True:
                for sprite in self.sprites:
                    sprite.move()
            else:
                time.sleep(1)
                self.j.itemconfig(self.game_over_text,state='normal')
            self.y.update_idletasks()
            self.y.update()
            time.sleep(0.01)

        
class Coords:
    def __init__(self,x1=0,y1=0,x2=0,y2=0):
        self.x1=x1
        self.y1=y1
        self.x2=x2
        self.y2=y2

def yemix(lo1,lo2):
    if (lo1.x1>lo2.x1 and lo1.x1<lo2.x2)\
        or (lo1.x2>lo2.x1 and lo1.x2<lo2.x2)\
        or (lo2.x1>lo1.x1 and lo2.x1<lo1.x2)\
        or (lo2.x2>lo1.x1 and lo2.x2<lo1.x2):
        return True
    else:
        return False
#c1=Coords(40,40,100,100)
#c2=Coords(50,50,150,150)
#print(yemix(c1,c2))

def yemiy(lo1,lo2):
    if (lo1.y1>lo2.y1 and lo1.y1<lo2.y2)\
        or (lo1.y2>lo2.y1 and lo1.y2<lo2.y2)\
        or (lo2.y1>lo1.y1 and lo2.y1<lo1.y2)\
        or (lo2.y2>lo1.y1 and lo2.y2<lo1.y2):
        return True
    else:
        return False

def collided_left(lo1,lo2):
    if yemiy(lo1,lo2):
        if lo1.x1<=lo2.x2 and lo1.x1>=lo2.x1:
            return True
    return False

def collided_right(lo1,lo2):
    if yemiy(lo1,lo2):
        if lo1.x2>=lo2.x1 and lo1.x2<=lo2.x2:
            return True
    return False

def collided_top(lo1,lo2):
    if yemix(lo1,lo2):
        if lo1.y1<=lo2.y2 and lo1.y1>=lo2.y1:
            return True
    return False

def collided_bottom(y,lo1,lo2):
    if yemix(lo1,lo2):
        y_new=lo1.y2+y
        if y_new>=lo2.y1 and y_new<=lo2.y2:
            return True
    return False

class Sprite:
    def __init__(self,game):
        self.game=game
        self.endgame=False
        self.coordinates=None
    def move(self):
        pass
    def coords(self):
        return self.coordinates

class SpritePlatform(Sprite):
    def __init__(self,game,photo_image,x,y,width,height):
        Sprite.__init__(self,game)
        self.photo_image=photo_image
        self.image=game.j.create_image(x,y,image=self.photo_image,anchor='nw')
        self.coordinates=Coords(x,y,x+width,y+height)

class SpriteStickMan(Sprite):
    def __init__(self,game):
        Sprite.__init__(self,game)
        self.images_left=[
            PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/figureL1.gif'),
            PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/figureL2.gif'),
            PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/figureL3.gif')
        ]
        self.images_right=[
            PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/figureR1.gif'),
            PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/figureR2.gif'),
            PhotoImage(file="C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/figureR3.gif")
        ]
        self.image=game.j.create_image(200,470,image=self.images_left[0],anchor='nw')
        self.x=-2
        self.y=0
        self.current_image=0
        self.current_image_add=1
        self.jump_count=0
        self.last_time=time.time()
        self.coordinates=Coords()
        game.j.bind_all('<KeyPress-Left>',self.torn_left)
        game.j.bind_all('<KeyPress-Right>',self.torn_right)
        game.j.bind_all('<space>',self.jump)

    def torn_left(self,eventt):
        if self.y==0:
            self.x=-2
    
    def torn_right(self,eventt):
        if self.y==0:
            self.x=2

    def jump(self,eventt):
        if self.y==0:
            self.y=-4
            self.jump_count=0

    def animate(self):
        if self.x!=0 and self.y==0:
            if time.time() - self.last_time > 0.1:
                self.last_time=time.time() 
                self.current_image+=self.current_image_add
                if self.current_image>=2:
                    self.current_image_add=-1
                if self.current_image<=0:
                    self.current_image_add=1
        if self.x<0:
            if self.y!=0:
                self.game.j.itemconfig(self.image,image=self.images_left[2])
            else:
                self.game.j.itemconfig(self.image,image=self.images_left[self.current_image])
        elif self.x>0:
            if self.y!=0:
                self.game.j.itemconfig(self.image,image=self.images_right[2])
            else:
                self.game.j.itemconfig(self.image,image=self.images_right[self.current_image])

    def coords(self):
        xy=self.game.j.coords(self.image)
        self.coordinates.x1=xy[0]
        self.coordinates.y1=xy[1]
        self.coordinates.x2=xy[0]+27
        self.coordinates.y2=xy[1]+30
        return self.coordinates
    
    def move(self):
        self.animate()
        if self.y<0:
            self.jump_count += 1
            if self.jump_count>20:
                self.y=4
        if self.y>0:
            self.jump_count -= 1
        lo=self.coords()
        left=True
        right=True
        top=True
        bottom=True
        falling=True
        if self.y>0 and lo.y2>=self.game.j_height:
            self.y=0
            bottom=False
        elif self.y<0 and lo.y1<=0:
            self.y=0
            top=False
        if self.x>0 and lo.x2>=self.game.j_width:
            self.x=0
            right=False
        elif self.x<0 and lo.x1<=0:
            self.x=0
            left=False

        for sprite in self.game.sprites:
            if sprite == self:
                continue
            sprite_lo=sprite.coords()
            if top and self.y<0 and collided_top(lo,sprite_lo):
                self.y= -self.y
                top = False
            if bottom and self.y>0 and collided_bottom(self.y,lo,sprite_lo):
                self.y = sprite_lo.y1-lo.y2
                if self.y<0:
                    self.y=0
                bottom=False
                top=False
            if bottom and falling and self.y==0 and lo.y2<self.game.j_height and collided_bottom(1,lo,sprite_lo):
                falling=False
            if left and self.x<0 and collided_left(lo,sprite_lo):
                self.x=0
                left=False
                if sprite.endgame:
                    self.end(sprite)
            if right and self.x>0 and collided_right(lo,sprite_lo):
                self.x=0
                right=False
                if sprite.endgame:
                    self.end(sprite)
        if falling and bottom and self.y==0 and lo.y2<self.game.j_height:
            self.y=4
        self.game.j.move(self.image,self.x,self.y)

    def end(self,sprite):
        self.game.running=True
        sprite.opendoor()
        time.sleep(1)
        self.game.j.itemconfig(self.image,state='hidden')
        sprite.closedoor()

class DoorSprite(Sprite):
    def __init__(self, game, x, y, width, height):
        Sprite.__init__(self, game)

        #Make the door appear to open when Mr. Stick Man reaches it (change door image to open), hide Mr. Stick Man, then close the door again.
        self.closed_door=PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/door1.gif')
        self.open_door=PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/door2.gif')
        self.image = game.j.create_image(x, y, image=self.closed_door, anchor='nw')
        self.coordinates = Coords(x, y, x + (width / 2), y + height)
        self.endgame = True

    def opendoor(self):
        self.game.j.itemconfig(self.image,image=self.open_door)
        self.game.y.update_idletasks()

    def closedoor(self):
        self.game.j.itemconfig(self.image,image=self.closed_door)
        self.game.y.update_idletasks()

#Make one or more platforms move left and right (a moving platform), so the playermust time jumps to ride them and reach the door.
class MovingPlatformSprite(SpritePlatform):
    def __init__(self,game,photo_image,x,y,width,height):
        SpritePlatform.__init__(self,game,photo_image,x,y,width,height)
        self.x=2
        self.counter=0
        self.last_time=time.time()
        self.width=width
        self.height=height

    def coords(self):
        xy=self.game.j.coords(self.image)
        self.coordinates.x1=xy[0]
        self.coordinates.y1=xy[1]
        self.coordinates.x2=xy[0]+self.width
        self.coordinates.y2=xy[1]+self.height
        return self.coordinates

    def move(self):
        if time.time()-self.last_time > 0.03:
            self.last_time=time.time()
            self.game.j.move(self.image,self.x,0)
            self.counter += 1
            if self.counter>20:
                self.x=self.x * -1
                self.counter=0

    

t = Game()
platform1=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform1.gif'),0,480,100,10)
platform2=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform1.gif'),150,440,100,10)
platform3=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform1.gif'),300,400,100,10)
platform4=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform1.gif'),300,160,100,10)
platform5=MovingPlatformSprite(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform2.gif'),175,350,66,10)
platform6=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform2.gif'),50,300,66,10)
platform7=MovingPlatformSprite(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform2.gif'),170,120,66,10)
platform8=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform2.gif'),45,60,66,10)
platform9=MovingPlatformSprite(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform1.gif'),170,250,100,10)
platform10=SpritePlatform(t,PhotoImage(file='C:/Users/EwaOluwa/OneDrive/Desktop/Documents/stickman/platform3.gif'),230,200,32,10)
t.sprites.append(platform1)
t.sprites.append(platform2)
t.sprites.append(platform3)
t.sprites.append(platform4)
t.sprites.append(platform5)
t.sprites.append(platform6)
t.sprites.append(platform7)
t.sprites.append(platform8)
t.sprites.append(platform9)
t.sprites.append(platform10)
door=DoorSprite(t,45,30,40,35)
t. sprites.append(door)
sms=SpriteStickMan(t)
t.sprites.append(sms)
t.mainloop()
  
