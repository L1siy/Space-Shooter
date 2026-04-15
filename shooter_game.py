from pygame import *
from time import sleep
from random import *
import sys
window = display.set_mode((1920,1080))
display.set_caption('Звездный патруль')
#создание виджетов
background = transform.scale(image.load('cosmos.jpg'),(1920,1080))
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
patrons = 100
patron = font3.render('Осталось патронов:'+str(patrons), 1, (255,255,255))

lab1 = font.Font(None,150)
lab2 = font.Font(None,50)
w_lab = lab1.render('Ты выиграл!',True,(255,255,255))
l_lab = lab1.render('Ты проиграл!',True,(255,255,255))
i_lab = lab2.render('Для того чтобы начать игру заного нажмите пробел,для выхода из игры нажмите ESC,',True,(255,255,255))
i_d_lab = lab2.render('после нажатия пробела количество убитых и пропущенных нло и патронов станет как в начале игры,',True,(255,255,255))
i_d2_lab = lab2.render('но нло остануться на своих местах. Хорошей игры!',True,(255,255,255))
#правила
lab_p = font.Font(None,50)
lab_pg = font.Font(None,150)
p1lab = lab_pg.render('Звездный патруль',True,(255,255,255))
p2lab = lab_p.render('ПРАВИЛА ИГРЫ: твоя цель защитить планету от налёта НЛО, для этого тебе нужно не дать более чем',True,(255,255,255))
p3lab = lab_p.render('50 кораблям НЛО пролететь к планете и победить 250 кораблей НЛО, иногда будут появлятся НЛО-',True,(255,255,255))
p4lab = lab_p.render('офицеры у них более плотная защита кораблей и их можно убить тоько ракетами.Также у тебя ограниченное ',True,(255,255,255))
p5lab = lab_p.render('количество патронов, за попaдание в НЛО тебе дают ещё патроны, но при промахе ты их теряешь.',True,(255,255,255))
p6lab = lab_p.render('Для атаки пулями нажимайте ЛКМ, ракетами - ПКМ.Для передвижения используйте клавиши:',True,(255,255,255))
p7lab = lab_p.render(' A - для движения влево, D - для движения вправо,ESC - для выхода из игры.Чтобы начать нажмите',True,(255,255,255))
p8lab = lab_p.render('пробел, для паузы нажмите TAB, для старта заново нажмите ENTER.И совет: опасайся метеоритов.',True,(255,255,255))
#пауза
lab_ps = font.Font(None,150)
lab_pss = font.Font(None,80)
p_lab = lab_ps.render('Пауза:',True,(255,255,255))
ps_lab = lab_pss.render('Чтобы снять с паузы нажмите пробел',True,(255,255,255))
#заново
lab_re = font.Font(None,150)
lab_res = font.Font(None,80)
re_lab = lab_re.render('Пауза:',True,(255,255,255))
res_lab = lab_res.render('Чтобы начать заново нажмите пробел',True,(255,255,255))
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
        global win_m
        global patrons
        if win_m == 250  or lost == 50 or patrons <= 0:
            self.rect.y -= 1000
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
        global win_m
        global patrons
        if win_m == 250  or lost == 50 or patrons <= 0:
            self.rect.y -= 1000
        if self.rect.y >= 1200:
            lost += 10
            self.rect.x = randint(100,1800)
            self.rect.y = 0
            window.blit(self.image,(self.rect.x,self.rect.y))
class BigBullet(GameSprite):
    def __init__(self,speed, picture,x,y):
        super().__init__(speed,picture,x,y)
        self.image = transform.scale(image.load(picture),(x,y))
        self.image = transform.smoothscale(image.load(picture),(120,170))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        self.rect.y -= self.speed
    def p_lose(self):
        global patrons
        patrons -= 10    
class Meteor(GameSprite):
    def __init__(self,speed,picture,x,y):
        super().__init__(speed,picture,x,y)
        self.image = transform.scale(image.load(picture),(x,y))
        self.image = transform.smoothscale(image.load(picture),(200,200))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        self.rect.y += self.speed
      



#создание
shatle = Player(10,'rocket.png',1000,850)
shatles = sprite.Group()
shatles.add(shatle)
monsters = sprite.Group()
bullets = sprite.Group()
bigbullets = sprite.Group()
bigboys = sprite.Group()
sed_boys = sprite.Group()
meteors = sprite.Group()
#цикл
clock = time.Clock()
FPS = 170
mon_col = 0
big_col = 0
sed_col = 0
score = 1
game = True
finish = True
roles = True
pause = False
lose = False
win = False
restat = False
colvo = 1
while game:
    #фон
    window.blit(background,(0,0))
    #правила
    if roles == True:
        window.blit(p1lab,(520,250))
        window.blit(p2lab,(60,500))
        window.blit(p3lab,(60,550))
        window.blit(p4lab,(60,600))
        window.blit(p5lab,(60,650))
        window.blit(p6lab,(60,700))
        window.blit(p7lab,(60,750))        
        window.blit(p8lab,(60,800))
    #ПАУЗА
    if pause == True:
        window.blit(p_lab,(870,400))
        window.blit(ps_lab,(530,500))
    if win == True:
        window.blit(w_lab,(650,400))
        window.blit(i_lab,(200,550))
        window.blit(i_d_lab,(170,600))
        window.blit(i_d2_lab,(530,650))    
    if lose == True:
        window.blit(l_lab,(650,400))
        window.blit(i_lab,(200,550))
        window.blit(i_d_lab,(170,600))
        window.blit(i_d2_lab,(530,650))
    #заново
    if restat == True:
        window.blit(re_lab,(870,400))
        window.blit(res_lab,(530,500))
    if finish != True:
        if colvo != 1:
            shatle = Player(10,'rocket.png',1000,850)
            shatles = sprite.Group()
            shatles.add(shatle)
            colvo += 1
        #счёт
        lose_st = font1.render('Пропущено:'+str(lost), 1, (255,255,255))
        window.blit(lose_st,(15,20))
        win_st = font2.render('Убито:'+str(win_m), 1, (255,255,255))
        window.blit(win_st,(15,90))
        patron = font3.render('Осталось патронов:'+str(patrons), 1, (255,255,255))
        window.blit(patron,(15,160))
        #метеорит
        if win_m == randint(10,500):
            meteor = Meteor(9,'asteroid.png',randint(100,1800),0)
            meteors.add(meteor)
        #монстры
        while mon_col != 4:
            monster = Monster(randint(1,4),'ufo0.png',randint(100,1800),0)
            monsters.add(monster)
            mon_col += 1
        if win_m == 10 or win_m == 20 or win_m == 30 or win_m == 40 or win_m == 50 or win_m == 60 or win_m == 70 or win_m == 80 or win_m == 90 or win_m == 100 or win_m == 110 or win_m == 120 or win_m == 130 or win_m == 140 or win_m == 150 or win_m == 160 or win_m == 170 or win_m == 180 or win_m == 190 or win_m == 200 or win_m == 210 or win_m == 220 or win_m == 230 or win_m == 240 or win_m == 249:
            while big_col != 1:
                bigboy = MonsterBig(3,'ufo2.png',randint(100,1800),0)
                bigboys.add(bigboy)
                big_col += 1
        while sed_col != 2:
            monster = Monster(5,'ufo1.png',randint(100,1800),0)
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
        score += 1
        #большие пули
        if mouses[2] and patrons > 0:
            bigbullet = BigBullet(5,'bigbullet.png',shatle.rect.x + 75,shatle.rect.y - 30)
            fire.play()
            bigbullets.add(bigbullet)
            bigbullet.p_lose()
        bigbullets.draw(window)
        #монстры
        monsters.draw(window)
        bigboys.draw(window)
        sed_boys.draw(window)
        meteors.draw(window)
        meteors.update()
        monsters.update()
        bigboys.update()
        sed_boys.update()
        #отрисовка
        shatles.draw(window)
        shatles.update()
        bullets.update()
        bigbullets.update()
        #пули убивают
        win_monsters = sprite.groupcollide(bullets,monsters,True,True)
        for w in win_monsters:
            win_m += 1
            mon_col -= 1
            patrons += 3
        big_monsters = sprite.groupcollide(bigbullets, bigboys,True,True)
        for b in big_monsters:
            big_col -= 1
            win_m += 1
            patrons += 10
        sed_monsters = sprite.groupcollide(bullets,sed_boys,True,True)
        for s in sed_monsters:
            win_m += 1
            sed_col -= 1
            patrons += 3
        sed2_monsters = sprite.groupcollide(bigbullets,sed_boys,True,True)
        for s2 in sed2_monsters:
            win_m += 1
            sed_col -= 1
            patrons += 3
        win2_monsters = sprite.groupcollide(bigbullets,monsters,True,True)
        for w2 in win2_monsters:
            win_m += 1
            mon_col -= 2
            patrons += 3
        big_monsters = sprite.groupcollide(bullets, bigboys,True,False)
        score = 0
        #проигрыш
        lose_shatles = sprite.groupcollide(shatles,meteors,True,True)
        for l in lose_shatles:
            finish = True
            roles = False
            pause = False
            lose = True
            lost = 0
            win_m = 0
            patrons = 100
            colvo -= 1
        if lost >= 50:
            finish = True
            roles = False
            pause = False
            lose = True
            lost = 0
            win_m = 0
            patrons = 100
        if patrons <= 0:
            finish = True
            roles = False
            pause = False
            lose = True
            lost = 0
            win_m = 0
            patrons = 100
        #победа
        if win_m >= 250:
            finish = True
            roles = False
            pause = False
            win = True
            lost = 0
            win_m = 0
            patrons = 100
    tab = key.get_pressed()
    if tab[K_ESCAPE]:
        sys.exit()
    if tab[K_SPACE]:
        finish = False
        roles = False
        pause = False
        win = False
        lose = False
        restat = False
    if tab[K_TAB]:
        finish = True
        pause = True
    if tab[K_RETURN]:
        finish = True
        roles = False
        pause = False
        lose = False
        restat = True
        lost = 0
        win_m = 0
        patrons = 100
    #другое
    for e in event.get():
        if e.type == QUIT:
            game = False
    #FPS
    if win_m > 180:
        FPS = 200
    clock.tick(FPS)
    display.update()
    