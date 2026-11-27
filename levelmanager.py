from puzzles import Wire,Resistor,Battery,Gate,TextBox
from mapManager import Map,Wall
from Player import Player
from copy import deepcopy
import json
with open("saveFile.json", "r") as file:
    levels = json.load(file)
def loadLevel(level):
    levelData = deepcopy(levels[level])
    texts = []
    mymap = Map(levelData["map"][0],levelData["map"][1])
    player = Player(mymap)
    battery = Battery(levelData["battery"][0],mymap,levelData["battery"][1])
    gate = Gate(levelData["gate"][0],mymap,levelData["gate"][1])
    for wire in levelData["wires"]:
        Wire(wire[0],wire[1],mymap)
    for resistor in levelData["resistors"]:
        Resistor(resistor[0],resistor[1],mymap,resistor[2])
    for wall in levelData["walls"]:
        Wall(mymap,wall)
    for text in levelData["Text"]:
        a = TextBox(text[0],text[1],text[2],text[3])
        texts.append(a)
    mymap.updateWires()
    return mymap,player,battery,gate,texts