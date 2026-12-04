import time, random
import board, digitalio
from PIL import Image, ImageDraw
from adafruit_rgb_display import st7789

from enemy import Enemy
from bullet import Bullet
from item import Item

W = H = 240
FPS = 20

cs  = digitalio.DigitalInOut(board.CE0)
dc  = digitalio.DigitalInOut(board.D25)
rst = digitalio.DigitalInOut(board.D24)

bl = digitalio.DigitalInOut(board.D26)
bl.switch_to_output()
bl.value = True

spi = board.SPI()
disp = st7789.ST7789(spi, width=W, height=H, rotation=180, y_offset=80,
                     cs=cs, dc=dc, rst=rst, baudrate=24000000)

def btn(pin):
    d = digitalio.DigitalInOut(pin)
    d.direction = digitalio.Direction.INPUT
    d.pull = digitalio.Pull.UP
    return d

def move(self, r, g, b, picture):
    self.position[0] -= self.speed

    if picture == 1:
        drawEnemy1(self.position[0] + self.speed, self.position[1], 10, 10, 25)
        drawEnemy1(self.position[0], self.position[1], r, g, b)
    elif picture == 2:
        drawEnemy2(self.position[0] + self.speed, self.position[1], 10, 10, 25)
        drawEnemy2(self.position[0], self.position[1], r, g, b)
    elif picture == 3:
        drawEnemy3(self.position[0] + self.speed, self.position[1], 10, 10, 25)
        drawEnemy3(self.position[0], self.position[1], r, g, b)
    elif picture == 4:
        drawBoss1(self.position[0] + self.speed, self.position[1], 10, 10, 25)
        drawBoss1(self.position[0], self.position[1], r, g, b)
    elif picture == 5:
        drawPowerUp(self.position[0] + self.speed, self.position[1], 10, 10, 25)
        drawPowerUp(self.position[0], self.position[1], r, g, b)
    elif picture == 6:
        drawBulletNumberUp(self.position[0] + self.speed, self.position[1], 10, 10, 25)
        drawBulletNumberUp(self.position[0], self.position[1], r, g, b)

def check(self, picture):
    if abs(self.position[0] - 41) <= 6:
        if picture == 1:
            drawEnemy1(self.position[0], self.position[1], 10, 10, 25)
        elif picture == 2:
            drawEnemy2(self.position[0], self.position[1], 10, 10, 25)
        elif picture == 3:
            drawEnemy3(self.position[0], self.position[1], 10, 10, 25)
        elif picture == 4:
            drawBoss1(self.position[0], self.position[1], 10, 10, 25)
        elif picture == 5:
            drawPowerUp(self.position[0], self.position[1], 10, 10, 25)
        elif picture == 6:
            drawBulletNumberUp(self.position[0], self.position[1], 10, 10, 25)
        
        self.position[0] = 240
        self.position[1] = random.randrange(40, 201, 80)
        return 1
    return 0

def bulletCheck(enemy, bullet, hp, picture):
    if abs(enemy.position[0] - bullet.position[0]) <= 6 and enemy.position[1] == bullet.position[1]:
        if enemy.time == 0:
            enemy.HP -= bullet.power
            enemy.time = 2
        
        if enemy.HP <= 0:
            if picture == 1:
                drawEnemy1(enemy.position[0], enemy.position[1], 10, 10, 25)
            elif picture == 2:
                drawEnemy2(enemy.position[0], enemy.position[1], 10, 10, 25)
            elif picture == 3:
                drawEnemy3(enemy.position[0], enemy.position[1], 10, 10, 25)
            elif picture == 4:
                drawBoss1(enemy.position[0], enemy.position[1], 10, 10, 25)
            disp.image(img)
            enemy.position[0] = 240
            enemy.position[1] = random.randrange(40, 201, 80)
            enemy.HP = hp
            
        bullet.speed = -10

def drawPlayer(x, y, r, g, b):
    color = (r, g, b)

    draw.ellipse(
        (x - 3, y - 11, x + 3, y - 5),
        fill=color
    )
    draw.line(
        (x, y - 5, x, y + 4),
        fill=color,
        width=4
    )
    draw.line(
        (x, y - 2, x + 6, y + 1),
        fill=color,
        width=3
    )
    draw.line(
        (x, y + 4, x - 4, y + 10),
        fill=color,
        width=3
    )
    draw.line(
        (x, y + 4, x + 4, y + 10),
        fill=color,
        width=3
    )

def drawBullet(x, y, r, g, b, score):
    if score % 5 == 0:
        draw.line(
            (x - 6, y - 5, x + 6, y, x - 6, y + 5),
            fill=(r, g, b),
            width=4
        )
    elif score % 5 == 1:
        draw.line(
            (x - 6, y - 3, x + 3, y - 6, x + 3, y + 6),
            fill=(r, g, b),
            width=4
        )
    elif score % 5 == 2:
        draw.line(
            (x - 5, y, x, y - 6, x + 5, y),
            fill=(r, g, b),
            width=4
        )
    elif score % 5 == 3:
        draw.line(
            (x + 6, y + 5, x - 6, y, x + 6, y - 5),
            fill=(r, g, b),
            width=4
        )
    else:
        draw.line(
            (x + 6, y + 3, x - 3, y + 6, x - 3, y - 6),
            fill=(r, g, b),
            width=4
        )

def drawEnemy1(x, y, r, g, b):
    color = (r, g, b)
    draw.ellipse(
        (x - 3, y - 11, x + 3, y - 5),
        fill=color
    )
    draw.line(
        (x - 2, y - 11, x + 3, y + 11),
        fill=color,
        width=2
    )
    draw.line(
        (x - 6, y, x, y),
        fill=color,
        width=2
    )
    draw.line(
        (x + 3, y + 11, x - 3, y + 15),
        fill=color,
        width=2
    )
    draw.line(
        (x + 3, y + 11, x + 6, y + 15),
        fill=color,
        width=2
    )

def drawEnemy2(x, y, r, g, b):
    color = (r, g, b)
    draw.ellipse(
        (x - 3, y - 11, x + 3, y - 5),
        fill=color
    )
    draw.line(
        (x - 2, y - 11, x + 3, y + 11),
        fill=color,
        width=2
    )
    draw.line(
        (x - 6, y, x, y),
        fill=color,
        width=2
    )
    draw.line(
        (x + 3, y + 11, x - 3, y + 15),
        fill=color,
        width=2
    )
    draw.line(
        (x + 3, y + 11, x + 6, y + 15),
        fill=color,
        width=2
    )
    draw.line(
        (x - 6, y - 11, x - 6, y + 15),
        fill=color,
        width=3
    )

def drawEnemy3(x, y, r, g, b):
    color = (r, g, b)
    draw.ellipse(
        (x - 3, y - 11, x + 3, y - 5),
        fill=color
    )
    draw.line(
        (x - 2, y - 11, x + 3, y + 11),
        fill=color,
        width=2
    )
    draw.line(
        (x - 6, y, x, y),
        fill=color,
        width=2
    )
    draw.line(
        (x + 3, y + 11, x - 3, y + 15),
        fill=color,
        width=2
    )
    draw.line(
        (x + 3, y + 11, x + 6, y + 15),
        fill=color,
        width=2
    )
    draw.line(
        (x, y - 5, x + 15, y + 15),
        fill=color,
        width=2
    )

def drawBoss1(x, y, r, g, b):
    color = (r, g, b)
    draw.ellipse(
        (x + 12, y - 11, x + 28, y - 5),
        fill=color
    )
    draw.ellipse(
        (x, y - 7, x + 40, y + 15),
        fill=color
    )

def drawPowerUp(x, y, r, g, b):
    color = (r, g, b)
    draw.line(
        (x, y - 11, x, y + 11),
        fill=color,
        width=2
    )
    draw.line(
        (x - 3, y + 5, x + 4, y + 5),
        fill=color,
        width=2
    )
    draw.line(
        (x + 4, y - 5, x + 12, y - 5),
        fill=color,
        width=2
    )
    draw.line(
        (x + 8, y - 9, x + 8, y - 1),
        fill=color,
        width=2
    )

def drawBulletNumberUp(x, y, r, g, b):
    color = (r, g, b)
    draw.line(
        (x - 6, y - 5, x + 6, y, x - 6, y + 5),
        fill=(r, g, b),
        width=4
    )
    draw.line(
        (x + 4, y - 7, x + 12, y - 7),
        fill=color,
        width=2
    )
    draw.line(
        (x + 8, y - 11, x + 8, y - 3),
        fill=color,
        width=2
    )
    
            
UP, DOWN = btn(board.D22), btn(board.D17)
LEFT, RIGHT = btn(board.D27), btn(board.D23)
A, B = btn(board.D5), btn(board.D6)
CENTER = btn(board.D4)

img = Image.new("RGB", (W, H))
draw = ImageDraw.Draw(img)

draw.rectangle((0, 0, W, H), fill=(10, 10, 25))
draw.rectangle((0, 78, 240, 82), fill=(255, 255, 255))
draw.rectangle((0, 0, 240, 4), fill=(255, 255, 255))
draw.line((40, 0, 42, 240), fill=(255, 0, 0))
draw.rectangle((0, 158, 240, 162), fill=(255, 255, 255))
draw.rectangle((0, 236, 240, 240), fill=(255, 255, 255))
disp.image(img)

player = [10, 120]
bullet1 = Bullet(10, 25, -100, -100)
bullet2 = Bullet(10, 25, -100, -100)

enemy1 = Enemy(50, 2, 240, 120, 0, 1)
enemy2 = Enemy(100, 1, 300, 120, 0, 0)
enemy3 = Enemy(50, 5, 300, 120, 0, 0)

boss1 = Enemy(300, 1, 300, 120, 0, 0)

powerUp = Item(5, 300, random.randrange(40, 201, 80))
bulletNumberUp = Item(5, 300, random.randrange(40, 201, 80))

bulletNumber = 1
hp = 5
score = 0


while True:
    if hp <= 0:
        draw.rectangle((0, 0, W, H), fill=(10, 10, 25))
        draw.text((90, 110), f"SCORE: {score}", fill=(255, 255, 255))
        draw.text((90, 130), "press A button", fill=(255, 255, 255))
        disp.image(img)
        while True:
            if not A.value:
                draw.rectangle((0, 0, W, H), fill=(10, 10, 25))
                draw.rectangle((0, 78, 240, 82), fill=(255, 255, 255))
                draw.rectangle((0, 0, 240, 4), fill=(255, 255, 255))
                draw.rectangle((40, 0, 42, 240), fill=(255, 0, 0))
                draw.rectangle((0, 158, 240, 162), fill=(255, 255, 255))
                draw.rectangle((0, 236, 240, 240), fill=(255, 255, 255))
                disp.image(img)

                player = [10, 120]
                bullet1 = Bullet(10, 25, -100, -100)
                bullet2 = Bullet(10, 25, -100, -100)

                enemy1 = Enemy(50, 2, 240, 120, 0, 1)
                enemy2 = Enemy(100, 1, 300, 120, 0, 0)
                enemy3 = Enemy(25, 5, 300, 120, 0, 0)

                boss1 = Enemy(500, 1, 300, 120, 0, 0)

                powerUp = Item(5, 300, random.randrange(40, 201, 80))
                bulletNumberUp = Item(5, 300, random.randrange(40, 201, 80))

                bulletNumber = 1
                hp = 5
                score = 0
                break

    score += 1
        
    now = time.monotonic()
    temp_p = player[1]
    temp_b1 = bullet1.position[0]
    temp_b2 = bullet2.position[0]

    if not UP.value:
        if player[1] < 200:
            player[1] += 80
    if not DOWN.value:
        if player[1] > 40:
            player[1] -= 80
    if not A.value and bullet1.ready == 1:
        bullet1.ready = 0
        bullet1.speed = 10
        draw.ellipse((temp_b1 - 6, bullet1.position[1] - 6,
                  temp_b1 + 6, bullet1.position[1] + 6), fill=(10, 10, 25))
        bullet1.position[0] = player[0] + 10
        bullet1.position[1] = player[1]
    elif not A.value and bullet2.ready == 1 and bulletNumber >= 2:
        bullet2.ready = 0
        bullet2.speed = 10
        draw.ellipse((temp_b2 - 6, bullet2.position[1] - 6,
                  temp_b2 + 6, bullet2.position[1] + 6), fill=(10, 10, 25))
        bullet2.position[0] = player[0] + 10
        bullet2.position[1] = player[1]
    if not B.value:
        draw.rectangle((0, 0, 240, 240), fill=(10, 10, 25))
        draw.text((100, 110), "PAUSE", fill=(255, 255, 255))
        drawEnemy1(25, 25, 255, 0, 255)
        draw.text((40, 25), "Normal", fill=(255, 255, 255))
        drawEnemy2(25, 70, 255, 255, 0)
        draw.text((40, 70), "Tank", fill=(255, 255, 255))
        drawEnemy3(20, 115, 255, 100, 100)
        draw.text((40, 115), "Fast", fill=(255, 255, 255))
        drawBoss1(15, 180, 0, 0, 100)
        draw.text((70, 180), "Boss", fill=(255, 255, 255))
        drawPowerUp(160, 35, 255, 150, 150)
        draw.text((175, 35), "Power Up", fill=(255, 255, 255))
        drawBulletNumberUp(160, 80, 255, 255, 255)
        draw.text((175, 80), "Number Up", fill=(255, 255, 255))
        disp.image(img)
        
        while True:
            if not A.value:
                draw.rectangle((100, 100, 200, 120), fill=(10, 10, 25))
                disp.image(img)
                
                draw.text((120, 110), "5", fill=(255, 255, 255))
                disp.image(img)
                time.sleep(1)
                draw.rectangle((100, 100, 200, 120), fill=(10, 10, 25))
                disp.image(img)
                
                draw.text((120, 110), "4", fill=(255, 255, 255))
                disp.image(img)
                time.sleep(1)
                draw.rectangle((100, 100, 200, 120), fill=(10, 10, 25))
                disp.image(img)
                
                draw.text((120, 110), "3", fill=(255, 255, 255))
                disp.image(img)
                time.sleep(1)
                draw.rectangle((100, 100, 200, 120), fill=(10, 10, 25))
                disp.image(img)
                
                draw.text((120, 110), "2", fill=(255, 255, 255))
                disp.image(img)
                time.sleep(1)
                draw.rectangle((100, 100, 200, 120), fill=(10, 10, 25))
                disp.image(img)
                
                draw.text((120, 110), "1", fill=(255, 255, 255))
                disp.image(img)
                time.sleep(1)
                draw.rectangle((100, 100, 200, 120), fill=(10, 10, 25))
                disp.image(img)

                draw.rectangle((0, 0, W, H), fill=(10, 10, 25))
                draw.rectangle((0, 78, 240, 82), fill=(255, 255, 255))
                draw.rectangle((0, 0, 240, 4), fill=(255, 255, 255))
                draw.rectangle((40, 0, 42, 240), fill=(255, 0, 0))
                draw.rectangle((0, 158, 240, 162), fill=(255, 255, 255))
                draw.rectangle((0, 236, 240, 240), fill=(255, 255, 255))
                break

    bullet1.position[0] += bullet1.speed
    bullet2.position[0] += bullet2.speed

    if bullet1.position[0] == 240:
        bullet1.speed = -10
    if bullet1.position[0] == 10:
        bullet1.speed = 0
    if bullet1.position[0] == 10 and bullet1.position[1] == player[1]:
        bullet1.ready = 1

    if bullet2.position[0] == 240:
        bullet2.speed = -10
    if bullet2.position[0] == 10:
        bullet2.speed = 0
    if bullet2.position[0] == 10 and bullet2.position[1] == player[1]:
        bullet2.ready = 1

    if enemy1.time > 0:
        enemy1.time -= 1
    if enemy2.time > 0:
        enemy2.time -= 1
    if enemy3.time > 0:
        enemy3.time -= 1
    if boss1.time > 0:
        boss1.time -= 1

    if enemy1.run == 1:
        move(enemy1, 255, 0, 255, 1)
        if check(enemy1, 1):
            hp -= 1
        bulletCheck(enemy1, bullet1, 50, 1)
        bulletCheck(enemy1, bullet2, 50, 1)

    if score == 240:
        enemy2.run = 1
    if enemy2.run == 1:
        move(enemy2, 255, 255, 0, 2)
        if check(enemy2, 2):
            hp -= 1
        bulletCheck(enemy2, bullet1, 100, 2)
        bulletCheck(enemy2, bullet2, 100, 2)

    if score == 588:
        enemy3.run = 1
    if enemy3.run == 1:
        move(enemy3, 255, 100, 100, 3)
        if check(enemy3, 3):
            hp -= 1
        bulletCheck(enemy3, bullet1, 50, 3)
        bulletCheck(enemy3, bullet2, 50, 3)

    if score == 1000:
        boss1.run = 1
        drawEnemy1(enemy1.position[0], enemy1.position[1], 10, 10, 25)
        enemy1.position[0] = 300
        enemy1.run = 0

        drawEnemy2(enemy2.position[0], enemy2.position[1], 10, 10, 25)
        enemy2.position[0] = 300
        enemy2.run = 0

    if boss1.run == 1:
        move(boss1, 0, 0, 100, 4)
        if check(boss1, 4):
            hp -= 3
            boss1.run = 0
        bulletCheck(boss1, bullet1, 0, 4)
        bulletCheck(boss1, bullet2, 0, 4)

    if boss1.HP <= 0:
        enemy1.run = 1
        enemy2.run = 1
        boss1.run = 0
    
    if powerUp.run and score >= 300:
        move(powerUp, 255, 150, 150, 5)
    if player[1] == powerUp.position[1] and check(powerUp, 5):
        powerUp.run = 0
        bullet1.power += 25
        bullet2.power += 25
    else:
        check(powerUp, 5)

    if bulletNumberUp.run and score >= 500:
        move(bulletNumberUp, 255, 255, 255, 6)
    if player[1] == bulletNumberUp.position[1] and check(bulletNumberUp, 6):
        bulletNumberUp.run = 0
        bulletNumber += 1
    else:
        check(bulletNumberUp, 6)
        

    drawBullet(temp_b1, bullet1.position[1], 10, 10, 25, score-1)
    if bullet1.ready == 0:
        drawBullet(bullet1.position[0], bullet1.position[1], 255, 200, 0, score)

    drawBullet(temp_b2, bullet2.position[1], 10, 10, 25, score+1)
    if bullet2.ready == 0:
        drawBullet(bullet2.position[0], bullet2.position[1], 255, 200, 0, score+2)

    drawPlayer(player[0], temp_p, 10, 10, 25)
    drawPlayer(player[0], player[1], 0, 220, 140)
    
    draw.rectangle((40, 0, 42, 240), fill=(255, 0, 0))
    draw.rectangle((0, 10, 35, 20), fill=(10, 10, 25))
    draw.rectangle((45, 10, 240, 20), fill=(10, 10, 25))
    draw.text((8, 8), f"HP: {hp}", fill=(255, 255, 255))
    draw.text((45, 8), f"SCORE: {score}", fill=(255, 255, 255))
    disp.image(img)

    time.sleep(max(0, 1 / FPS - (time.monotonic() - now)))