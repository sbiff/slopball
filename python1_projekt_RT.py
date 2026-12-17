import pygame as pg   
import random

pg.init()
screen = pg.display.set_mode((1280, 720))           #mängu aken
pg.display.set_caption("Slop ball")
clock = pg.time.Clock()

GRAVITY = 0.5
JUMP = -9.0
PILLAR_WIDTH = 100
GAP = 200                                           #augu suurus postide vahel
PILLAR_SPEED = 5
PILLAR_DISTANCE = 450                               #kaugus postide vahel


def random_gap():                                   #annab augule suvalise kõrguse
    return random.randint(100, 720 - 100 - GAP)


def reset_game():                                   #paneb kõik algusesse tagasi
     player_pos = pg.Vector2(200, 300)
     velocity = 0.0
     score = 0
     pillars = []
     for i in range(3):                              #teeb 3 posti
        x = 800 + i * PILLAR_DISTANCE
        pillars.append({"x": x, "gap_y": random_gap(), "passed": False})
     return player_pos, velocity, pillars, score


def pillar_rects(pillar):                           #ülemine ja alumine post
    top = pg.Rect(pillar["x"], 0, PILLAR_WIDTH, pillar["gap_y"])
    bottom_y = pillar["gap_y"] + GAP
    bottom = pg.Rect(pillar["x"], bottom_y, PILLAR_WIDTH, 720 - bottom_y)
    return top, bottom


def check_collision(player_pos, pillars):           #kas pall põrkas kokku
    if player_pos.y - 20 < 0 or player_pos.y + 20 > 720:
        return True
    player_rect = pg.Rect(player_pos.x - 20, player_pos.y - 20, 40, 40)
    for pillar in pillars:
        top, bottom = pillar_rects(pillar)
        if player_rect.colliderect(top) or player_rect.colliderect(bottom):
            return True
    return False


def show_score(score, game_over):                   #näitab skoori akna pealkirjas
    if game_over:
        pg.display.set_caption("Mäng läbi! Skoor: " + str(score) + " - vajuta SPACE")
    else:
        pg.display.set_caption("Slop ball- Skoor: " + str(score))


player_pos, velocity, pillars, score = reset_game()
game_over = False
running = True

while running:

    for event in pg.event.get():
        if event.type == pg.QUIT:                   #paneb mängu kinni
            running = False
        if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
            if game_over:                           #uus mäng
                player_pos, velocity, pillars, score = reset_game()
                game_over = False
            else:                                   #hüpe
                velocity = JUMP

    if not game_over:
        velocity += GRAVITY                         #gravity
        player_pos.y += velocity

        for pillar in pillars:
            pillar["x"] -= PILLAR_SPEED             #liigutab posti vasakule
            if pillar["x"] < -PILLAR_WIDTH:         #post läks ekraanist välja
                pillar["x"] += 3 * PILLAR_DISTANCE
                pillar["gap_y"] = random_gap()
                pillar["passed"] = False
            if not pillar["passed"] and pillar["x"] + PILLAR_WIDTH < player_pos.x:
                pillar["passed"] = True             #pall läks postist mööda
                score += 1

        if check_collision(player_pos, pillars):
            game_over = True

    screen.fill("white")                            #joonistab tausta

    for pillar in pillars:                          #joonistab postid
        top, bottom = pillar_rects(pillar)
        pg.draw.rect(screen, "green", top)
        pg.draw.rect(screen, "green", bottom)

    pg.draw.circle(screen, "red", player_pos, 20)   #joonistab palli
    pg.draw.rect(screen, "blue", pg.Rect(player_pos.x - 20, player_pos.y - 20, 40, 40), 2)


    show_score(score, game_over)

    pg.display.flip()                               #näitab kõike ekraanil
    clock.tick(60)                                  #fps

pg.quit()
