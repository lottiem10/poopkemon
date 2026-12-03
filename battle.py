import json
import math as maths
import random as rand

pikachu = {
    "atk" : 20,
    "def" : 10,
    "speed": 100,
    "maxHp": 100,
    "hp" : 100
}
zigzagoon = {
    "atk" : 15,
    "def" : 15,
    "speed": 80,
    "maxHp": 120,
    "hp" : 120
}

stats = {}

def damage():
    with open("../data/moves.json","r") as f:
        moves=json.load(f)
    with open("../data/box.json", "r") as f:
        box=json.load(f)

    print("your opponents HP is 120")
    print("Your HP is 100")
    print("pikachu's moves:")
    for i in box["pikachu"]["moves"]:
        print(i)
    
    go = True
    while go:
        choice=input(str("Which move would you like to do: "))
        if choice not in box["pikachu"]["moves"]:
            print("Move not found!")
        else:
            go = False

    dmg=maths.floor((( moves[choice]["pwr"] + pikachu["atk"]) * statModCalc("pikachu", "atk")) - (zigzagoon["def"] * statModCalc("zigagoon", "def")))
    zigzagoon["hp"] -= dmg

    statModChange("zigzagoon", choice)

    print("your opponent took",dmg,"damage")
    print("your HP is currently 100")
    print("Your opponents new HP is", zigzagoon["hp"])
    oppmove=(rand.randint(0,1))
    
    oppmove=list(moves)[oppmove]
    dmg1=maths.floor(((moves[oppmove]["pwr"] + zigzagoon["atk"]) * statModCalc("zigzagoon", "atk")) - (pikachu["def"] * statModCalc("pikachu", "def")))
    pikachu["hp"] -= dmg
    print("you took",dmg1,"damage from your opponent")
    print("your new hp is", pikachu["hp"])
    
def statModChange(pkmn, move):
    global stats
    with open("../data/moves.json","r") as f:
        moves=json.load(f)
        move = moves[move]
    try:
        for k, v in move["mod"].items():
            try:
                stats[pkmn][k] += v
            except:
                stats[pkmn] = {k : 0}
                stats[pkmn][k] += v
            if stats[pkmn][k] > 1:
                print(f"{pkmn}'s {k} increased!")
            if stats[pkmn][k] < 1:
                print(f"{pkmn}'s {k} decreased!")
    except:
        return(0, 0)
        
def statModCalc(pkmn, stat):
    try:
        if stats[pkmn][stat] > 0:
            return((2 + stats[pkmn][stat])/2)
        elif stats[pkmn][stat] < 0:
            return(2/(2 + (-1 * stats[pkmn][stat])))
    except KeyError:
        return(1)

