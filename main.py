#import all of the dependancies
import pygame
from MenuManager import StartingScreen,getInputs,LevelMenu,LevelOverScreen
from levelmanager import loadLevel,levels
import json

# set all of the variables required to run the game
width,height = 800,600
started = False
running = True
test = True
won = False
levelStartTime = 0
previous = []
clock = pygame.time.Clock() #this keeps track of the time

#initialize the mixer and pygame
pygame.init()
pygame.mixer.init()

#create the display
display = pygame.display.set_mode((width, height))

#load and play the background music using the built in pygame mixer
pygame.mixer.music.load("Assets/Soundtrack.wav")
pygame.mixer.music.play(-1,0,13000)


#this is the starting screen that has the main menu and play
while not started:
  started = StartingScreen(display)
if started == "quit": #if the player closes the window
  running = False

#main game loop  
while running:
  #this is the level menu and it shows the menu until a player chooses a level
  levelNumber=LevelMenu(display)

  if levelNumber:
    display.fill("black")
    mymap,player,battery,gate,texts = loadLevel(levelNumber) # loads the level
    pygame.display.flip()

    #sets the variables needed to run the level
    levelrunning = True
    levelStartTime = pygame.time.get_ticks()
    won = False

  else: #if player quit the tab
    running = False
    break

  while levelrunning:#level loop
    running,test,previous,won = getInputs(player,battery,mymap,gate,test,previous,won,texts) # this function handles all of the player input     
    display.fill("gray44") # background colour for the display
    #draws the player and grid
    mymap.drawGrid(display)
    player.drawPlayer(display)

    #this bit is mainly for level one ,if there are any textboxes in the game it checks whether or not the player has done whats 
    #shown on the textbox and pops it from the stack
    if len(texts) >= 1:
      if texts[len(texts) - 1].GetFullfilled():
        texts.remove(texts[len(texts) - 1])
      else:
        texts[len(texts) - 1].draw(display)
    #updates the clock and display
    pygame.display.update()
    clock.tick(60)

    #if the player has won
    if won:
      if player.Position() == gate.Position():
        #calculate the time taken to finish that level
        timeTaken = (pygame.time.get_ticks() - levelStartTime) / 1000
        #if the current time is faster than the fastest time then replace the fastest time with the current time
        if levels[str(levelNumber)]["fastestTime"] == 0 or timeTaken < levels[str(levelNumber)]["fastestTime"]:
          levels[str(levelNumber)]["fastestTime"] = timeTaken
        levels[str(levelNumber)]["completed"] = True
        #save all of the progress by updating the json file 
        with open("SaveFile.json", "w",encoding="utf-8") as file:
          json.dump(levels, file, indent=4)

          while True:
            if LevelOverScreen(display,levelNumber,timeTaken,levels[str(levelNumber)]["fastestTime"]):
              #check when the player presses continue after the level 
              break
            else:
              continue
        levelrunning = False
      elif won == "exit":
        levelrunning = False
    if not running:
      break
    

