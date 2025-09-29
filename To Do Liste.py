

todoliste = []
# Aufgabe hinzufügen
# Aktion -> hinzufügen, entfernen , anzeigen oder beenden 


#To-Do Liste
while True:
    aktion =input('Möchtest du eine Aufgabe hinzufügen, entfernen, anzeigen oder beenden (hinzufügen / anzeigen / entfernen / beenden)')
    #hinzufügen
    if aktion =='hinzufügen':
        aufgabe = input('Welche Aufgabe willst du hinzufügen? ')
        todoliste.append(aufgabe)
        print('Aufgabe wurde zur To-Do Liste hinzugegügt')
    #entfernen    
    elif aktion == 'entfernen':
        aufgabe = input('Welchen Aufgabe  willst du entfernen? ')
        if aufgabe in todoliste:
            todoliste.remove(aufgabe)
            print('Aufgabe wurde aus der To-Do Liste gelöscht')
        else:
            print('Die Aufgabe gibt es nicht')
    #anzeigen        
    elif aktion == 'anzeigen':
        print('Deine todosliste')
        print(todoliste)
    #beenden
    elif aktion == 'beenden':
        print('Die To-Do Liste wurde beendet')
        break
    else:
        print('Du musst das richtig eingeben')











