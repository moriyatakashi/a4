#!/usr/bin/env python3
# original tiny rpg, no copyrighted assets
hp=20; gold=0
print("tiny RPG start HP",hp)
print("commands: walk status exit")
import random
while True:
    try: s=input("> ").strip()
    except EOFError: break
    if s=="exit": break
    elif s=="status": print("HP",hp,"gold",gold)
    elif s=="walk":
        if random.random()<0.5: print("nothing")
        else:
            dmg=random.randint(1,5); hp-=dmg; gold+=3; print("monster! -",dmg,"HP, +3 gold")
            if hp<=0: print("game over"); break
    elif s: print("unknown")
