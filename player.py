import json

def partySel():
    print("Your box:")
    with open("../data/box.json", "r") as f:
        b = json.load(f)

    for k, v in b.items():
        print(f"{k}: lv{v["lv"]}") # prints list of pokemon and their level

    print("Pick your Pokémon for your party!")

    party = []
    go = True
    while go:
        choice = input("Enter a pokemon (type done to exit) : ")

        try:
            b[choice]
            party.append(choice)
        except KeyError:
            if choice in ["done", "Done"]:
                go = False
            else:
                print("could not find pokémon in box!")
            
            with open("../data/player.json", "r") as f:
                d = json.load(f)
                d["party"] = party
            with open("../data/player.json", "w") as f:
                json.dump(d, f)

partySel()