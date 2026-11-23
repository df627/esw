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

def move(self, r, g, b):
    self.position[0] -= self.speed
    draw.ellipse((self.position[0] - 6 + self.speed, self.position[1] - 6,
                  self.position[0] + 6 + self.speed, self.position[1] + 6), fill=(10, 10, 25))
    draw.ellipse((self.position[0] - 6, self.position[1] - 6,
                  self.position[0] + 6, self.position[1] + 6), fill=(r, g, b))

def check(self):
    if abs(self.position[0] - 41) <= 6:
        draw.ellipse((self.position[0] - 6, self.position[1] - 6,
                  self.position[0] + 6, self.position[1] + 6), fill=(10, 10, 25))
        self.position[0] = 240
        self.position[1] = random.randrange(40, 201, 80)
        return 1
    return 0

def bulletCheck(enemy, bullet, hp):
    if abs(enemy.position[0] - bullet.position[0]) <= 6 and enemy.position[1] == bullet.position[1]:
        if enemy.time == 0:
            enemy.HP -= bullet.power
            enemy.time = 3
        
        if enemy.HP <= 0:
            draw.ellipse((enemy.position[0] - 6, enemy.position[1] - 6,
                      enemy.position[0] + 6, enemy.position[1] + 6), fill=(10, 10, 25))
            disp.image(img)
            enemy.position[0] = 240
            enemy.position[1] = random.randrange(40, 201, 80)
            enemy.HP = hp
            
        bullet.speed = -10
            
UP, DOWN = btn(board.D22), btn(board.D17)
LEFT, RIGHT = btn(board.D27), btn(board.D23)
A, B = btn(board.D5), btn(board.D6)
CENTER = btn(board.D4)

img = Image.new("RGB", (W, H))
draw = ImageDraw.Draw(img)

draw.rectangle((0, 0, W, H), fill=(10, 10, 25))
draw.rectangle((0, 78, 240, 82), fill=(255, 255, 255))
draw.rectangle((0, 0, 240, 4), fill=(255, 255, 255))
draw.rectangle((40, 0, 42, 240), fill=(255, 0, 0))
draw.rectangle((0, 158, 240, 162), fill=(255, 255, 255))
draw.rectangle((0, 236, 240, 240), fill=(255, 255, 255))
disp.image(img)

player = [10, 120]
bullet = Bullet(10, 25, -100, -100)

enemy1 = Enemy(50, 2, 240, 120, 0)
enemy2 = Enemy(100, 1, 300, 120, 0)
enemy3 = Enemy(25, 5, 300, 120, 0)

powerUp = Item(5, 300, random.randrange(40, 201, 80))
speedUp = Item(5, 300, random.randrange(40, 201, 80))

hp = 5
score = 0
ready = 1

while True:
    if hp == 0:
        quit()

    score += 1
        
    now = time.monotonic()
    temp_p = player[1]
    temp_b = bullet.position[0]

    if not UP.value:
        if player[1] < 200:
            player[1] += 80
    if not DOWN.value:
        if player[1] > 40:
            player[1] -= 80
    if not A.value and ready == 1:
        ready = 0
        bullet.speed = 10
        draw.ellipse((temp_b - 6, bullet.position[1] - 6,
                  temp_b + 6, bullet.position[1] + 6), fill=(10, 10, 25))
        bullet.position[0] = player[0] + 10
        bullet.position[1] = player[1]
    if not B.value:
        draw.text((120, 110), "PAUSE", fill=(255, 255, 255))
        disp.image(img)
        while True:
            if not A.value:
                draw.text((120, 110), "PAUSE", fill=(255, 255, 255))
                break
        pass
        # 일시 정지 만들기

    bullet.position[0] += bullet.speed

    if bullet.position[0] == 240:
        bullet.speed = -10

    if bullet.position[0] == 10:
        ready = 1

    if enemy1.time > 0:
        enemy1.time -= 1
    if enemy2.time > 0:
        enemy2.time -= 1
    if enemy3.time > 0:
        enemy3.time -= 1
        
    move(enemy1, 255, 0, 255)
    if check(enemy1):
        hp -= 1
    bulletCheck(enemy1, bullet, 50)

    if score >= 240:
        move(enemy2, 255, 255, 0)
    if check(enemy2):
        hp -= 1
    bulletCheck(enemy2, bullet, 100)

    if score >= 588:
        move(enemy3, 255, 100, 100)
    if check(enemy3):
        hp -= 1
    bulletCheck(enemy3, bullet, 25)

    if powerUp.run:
        move(powerUp, 120, 255, 120)
    if check(powerUp):
        powerUp.run = 0
        bullet.power += 25
    
    draw.ellipse((temp_b - 6, bullet.position[1] - 6,
                  temp_b + 6, bullet.position[1] + 6), fill=(10, 10, 25))
    draw.ellipse((bullet.position[0] - 6, bullet.position[1] - 6,
                  bullet.position[0] + 6, bullet.position[1] + 6), fill=(255, 200, 0))
    
    draw.rectangle((player[0] - 20, temp_p - 6,
                    player[0] + 20, temp_p + 6), fill=(10, 10, 25))
    draw.rectangle((player[0] - 20, player[1] - 6,
                    player[0] + 20, player[1] + 6), fill=(0, 220, 140))
    
    draw.rectangle((40, 0, 42, 240), fill=(255, 0, 0))
    draw.rectangle((0, 10, 35, 20), fill=(10, 10, 25))
    draw.rectangle((45, 10, 240, 20), fill=(10, 10, 25))
    draw.text((8, 8), f"HP: {hp}", fill=(255, 255, 255))
    draw.text((45, 8), f"SCORE: {score}", fill=(255, 255, 255))
    disp.image(img)

    time.sleep(max(0, 1 / FPS - (time.monotonic() - now)))