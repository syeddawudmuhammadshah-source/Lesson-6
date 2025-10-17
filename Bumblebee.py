import pgzrun
from random import randint

TITLE = "Bumblebee"
WIDTH = 500
HEIGHT = 500

score = 0

game_over = False 

bee = Actor("bee")
bee.pos = 100,100

flower = Actor("flower")
flower.pos = 200,200

def draw():
    screen.blit("background",(0,0))
    flower.draw()
    bee.draw()
    screen.draw.text("score:"+str("score"),color = "black" , topleft = (10,10))
    if game_over:
        screen.fill("black")
        screen.draw.text("Time up!",color = "white", center = (10,10))


def place_flower():
    flower.x = randint(70,(WIDTH - 70))
    flower.y = randint(70,(WIDTH - 70))

def update():
     global score
    if keyboard.left:
        bee.x = bee.x - 2
    if keyboard.right:
        bee.x = bee.x + 2
    if keyboard.up:
        bee.y = bee.y - 2
    if keyboard.down:
        bee.y = bee.y + 2

    flower_collected = bee.colliderect(flower)
    if flower_collected:
         score += 1
        place_flower()

def time_up():
    global game_over
    game_over = True
clock.schedule(time_up, 60.0)



pgzrun.go()


























