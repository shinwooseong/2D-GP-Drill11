import random
from pico2d import *

import game_framework
import game_world

from boy import Boy
from grass import Grass
from ball import Ball
from zombie import Zombie





boy = None

def handle_events():
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy

    # 땅에 있는 공과 좀비는 안죽음 -> 날아가는 공에만 죽게 만들기.
    zombies = [Zombie() for i in range(4)]
    game_world.add_objects(zombies,1)



    grass = Grass()
    game_world.add_object(grass, 0)
    game_world.add_collision_pairs('grass:ball', grass, None)

    boy = Boy()
    game_world.add_object(boy, 1)

    # 바닥 공 배치
    global balls
    balls = [Ball(random.randint(100,1600-100), 60, 0) for _ in range(30)]
    game_world.add_objects(balls,1)

    #충돌 검사가 필요한 페어를 등록
    game_world.add_collision_pairs('boy:ball', boy, None)
    for zombie in zombies:
        game_world.add_collision_pairs('zombies:ball', zombie, None)
        game_world.add_collision_pairs('boy:zombies', boy, None)
        game_world.add_collision_pairs('boy:zombies', None, zombies)

    for ball in balls:
        game_world.add_collision_pairs('boy:ball', None, ball)
        game_world.add_collision_pairs('zombies:ball', None, ball)


def update():
    game_world.update()
    # 게임 내 모든 객체가 업데이트가 끝났기 때문에, 그에 따른 충돌 검사 필요.
    game_world.handle_collision()


def draw():
    clear_canvas()
    game_world.render()
    update_canvas()


def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

