'''this function reads the saveFile with all of the level information and instantiates the objects
    for each level it instantiates a map, battery and gate then all of the walls, resistors, wires
    and textboxes'''

#all of the imports
from puzzles import Wire,Resistor,Battery,Gate,TextBox
from mapManager import Map,Wall
from Player import Player
from copy import deepcopy
import json

#opening the json file using the json library
with open("saveFile.json", "r") as file:
    levels = json.load(file)


def loadLevel(level):
    #all of the variables needed
    levelData = deepcopy(levels[level])#deepcopy makes a new pointer to a new list so it doesnt change the original
    texts = []

    #instantiate all of the single things 
    mymap = Map(levelData["map"][0],levelData["map"][1])
    player = Player(mymap)
    battery = Battery(levelData["battery"][0],mymap,levelData["battery"][1])
    gate = Gate(levelData["gate"][0],mymap,levelData["gate"][1])

    #instantiate all of the things there can be multiple of
    for wire in levelData["wires"]:
        Wire(wire[0],wire[1],mymap)
    for resistor in levelData["resistors"]:
        Resistor(resistor[0],resistor[1],mymap,resistor[2])
    for wall in levelData["walls"]:
        Wall(mymap,wall)
    for text in levelData["Text"]:
        a = TextBox(text[0],text[1],text[2],text[3])
        texts.append(a)

    #update and return all values needed for other functions
    mymap.updateWires()
    return mymap,player,battery,gate,texts