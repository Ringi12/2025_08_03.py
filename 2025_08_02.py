import random, pgzrun, pyautogui

WIDTH, HEIGHT = pyautogui.size()
TITLE = "Connect the pictures!"

places = []


actor_names = ["capitol.png", "eiffeltower.png", "greatwall.png", "japan.png", "vletnam.png"]
for name in actor_names:
    actor = Actor(name)
    actor.pos = random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)
    places.append(actor)

def draw():
    screen.clear()
    for actor in places:
        actor.draw()

pgzrun.go()
