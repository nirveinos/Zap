import pygame
from mapManager import Map,Wall
from puzzles import Wire,Battery,Gate,Resistor
from Player import Player
from MenuManager import StartingScreen,getInputs,LevelMenu,LevelOverScreen
from levelmanager import loadLevel,levels
import json
width,height = 800,600
started = False
running = True
test = True
won = False
levelStartTime = 0
clock = pygame.time.Clock()
pygame.init()
pygame.mixer.init()
display = pygame.display.set_mode((width, height))
previous = []
pygame.mixer.music.load("Assets/Soundtrack.wav")
pygame.mixer.music.play(-1,0,26000)

while not started:
  started = StartingScreen(display)
if started == "quit":
  running = False
while running:
  levelNumber=LevelMenu(display)
  if levelNumber:
    display.fill("black")
    mymap,player,battery,gate,texts = loadLevel(levelNumber)
    pygame.display.flip()
    levelrunning = True
    levelStartTime = pygame.time.get_ticks()
    won = False
  else:
    running = False
    break
  while levelrunning:
    flags = pygame.display.get_surface().get_flags()
    running,test,previous,won = getInputs(player,battery,mymap,gate,test,previous,won,texts)      
    display.fill("gray44")
    mymap.drawGrid(display)
    player.drawPlayer(display)
    if len(texts) >= 1:
      if texts[len(texts) - 1].GetFullfilled():
        texts.remove(texts[len(texts) - 1])
      else:
        texts[len(texts) - 1].draw(display)
    pygame.display.update()
    clock.tick(60)
    if won:
      if player.Position() == gate.Position():
        timeTaken = (pygame.time.get_ticks() - levelStartTime) / 1000
        if levels[str(levelNumber)]["fastestTime"] == 0 or timeTaken < levels[str(levelNumber)]["fastestTime"]:
          levels[str(levelNumber)]["fastestTime"] = timeTaken
        levels[str(levelNumber)]["completed"] = True
        with open("SaveFile.json", "w",encoding="utf-8") as file:
          json.dump(levels, file, indent=4)
          while True:
            if LevelOverScreen(display,levelNumber,timeTaken,levels[str(levelNumber)]["fastestTime"]):
              break
            else:
              continue
        levelrunning = False
    if not running:
      break
    

