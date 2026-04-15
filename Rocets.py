from pygame import *
from time import sleep
from random import *
#окнo
window = display.set_mode((1920,1080))
display.set_caption('Rocets')
#создание виджетов
background = transform.scale(image.load('galaxy.jpg'),(1920,1080))
#МУЗЫКА
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
mixer.music.set_volume(0.1)
fire = mixer.Sound('fire.ogg')
#надпись
lost = 0
font.init()
font1 = font.Font(None,80)
font2 = font.Font(None,80)
font3 = font.Font(None,80)
lose_st = font1.render('Пропущено:'+str(lost), 1, (255,255,255))
win_m = 0
win_st = font2.render('Убито:'+str(win_m), 1, (255,255,255))
patrons = 10
patron = font3.render('Осталось патронов:'+str(patrons), 1, (255,255,255))

lab = font.Font(None,80)
l_lab = lab.render('You lose!',True,(255,0,0))
#классы
class GameSprite(sprite.Sprite):
    def __init__(self,speed,picture,x,y):
        super().__init__()
        self.image = transform.scale(image.load(picture),(x,y))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player(GameSprite):
    def __init__(self,speed,picture,x,y,):
        super().__init__(speed,picture,x,y)
        self.image = transform.scale(image.load(picture),(x,y))
        self.image = transform.smoothscale(image.load(picture),(250,230))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        keys = key.get_pressed()
        if keys[K_d]:
            self.rect.x += self.speed
        if keys[K_a]:
            self.rect.x -= self.speed
class Monster(GameSprite):
    def __init__(self,speed,picture,x,y):
        super().__init__(speed,picture,x,y)
        self.image = transform.scale(image.load(picture),(x,y))
        self.image = transform.smoothscale(image.load(picture),(200,130))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y >= 1200:
            lost += 1
            self.rect.x = randint(100,1800)
            self.rect.y = 0
            window.blit(self.image,(self.rect.x,self.rect.y))
class Bullet(GameSprite):
    def __init__(self,speed, picture,x,y):
        super().__init__(speed,picture,x,y)
        self.image = transform.scale(image.load(picture),(x,y))
        self.image = transform.smoothscale(image.load(picture),(20,30))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        self.rect.y -= self.speed
    def p_lose(self):
        global patrons
        patrons -= 1
class MonsterBig(GameSprite):
    def __init__(self,speed,picture,x,y):
        super().__init__(speed,picture,x,y)
        self.image = transform.scale(image.load(picture),(x,y))
        self.image = transform.smoothscale(image.load(picture),(400,260))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y >= 1200:
            lost += 1
            self.rect.x = randint(100,1800)
            self.rect.y = 0
            window.blit(self.image,(self.rect.x,self.rect.y))


#создание
shatle = Player(10,'rocket.png',1000,850)
monsters = sprite.Group()
bullets = sprite.Group()
bigboys = sprite.Group()
sed_boys = sprite.Group()
ufos = ['ufo0.png','ufo1.png']
#цикл
clock = time.Clock()
FPS = 90
mon_col = 0
big_col = 0
sed_col = 0
score = 1 
game = True
while game:
    score += 1
    window.blit(background,(0,0))
    #счёт
    lose_st = font1.render('Пропущено:'+str(lost), 1, (255,255,255))
    window.blit(lose_st,(15,20))
    win_st = font2.render('Убито:'+str(win_m), 1, (255,255,255))
    window.blit(win_st,(15,90))
    patron = font3.render('Осталось патронов:'+str(patrons), 1, (255,255,255))
    window.blit(patron,(15,160))
    #монстры
    while mon_col != 5:
        monster = Monster(randint(1,4),ufos[0],randint(100,1800),0)
        monsters.add(monster)
        mon_col += 1
    if win_m >= 1 and big_col == 0:
        bigboy = MonsterBig(1,'ufo.png',randint(100,1800),0)
        bigboys.add(bigboy)
        big_col += 1
    while sed_col != 2:
        monster = Monster(4,ufos[1],randint(100,1800),0)
        sed_boys.add(monster)
        sed_col += 1
    #пули
    mouses = mouse.get_pressed()
    if mouses[0] and patrons > 0:
        bullet = Bullet(5,'bullet.png',shatle.rect.x + 115,shatle.rect.y - 30)
        fire.play()
        bullets.add(bullet)
        bullet.p_lose()
    bullets.draw(window)
    #монстры
    monsters.draw(window)
    monsters.update()
    #отрисовка
    shatle.reset()
    shatle.update()
    bullets.update()
    bigboys.update()
    sed_boys.update()
    #пули убивают
    win_monsters = sprite.groupcollide(bullets,monsters,True,True)
    for w in win_monsters:
        win_m += 1
        mon_col -= 1
        patrons += 3
    big_monsters = sprite.groupcollide(bullets, bigboys,True,True)
    for b in big_monsters:
        big_col -= 1
        win_m += 1
        patrons += 3
    sed_monsters = sprite.groupcollide(bullets,sed_boys,True,True)
    for s in sed_monsters:
        win_m += 1
        sed_col -= 1
        patrons += 3
    #проигрыш
    if lost == 5:
        lost = 0
        win_m = 0
        window.blit(l_lab,(960,540))
    #другое
    for e in event.get():
        if e.type == QUIT:
            game = False
    score = 0
    #FPS
    clock.tick(FPS)
    display.update()
    