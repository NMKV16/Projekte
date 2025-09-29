#Zahlraten von 1-100 

from random import randint
zahl = randint(1,100)

print('Rate eine Zahl zwischen 1 und 100')

while True:
    versuch = int(input('Rate die Zahl: '))
    if versuch == zahl:
        print('Du hast die Zahl erraten!')
        break
    elif versuch < zahl:
        print('Die Zahl ist zu klein')
    else:
         print('Die Zahl ist zu groß')   





