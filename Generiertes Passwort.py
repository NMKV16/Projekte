import random
import string

def passwort_erstellen():
    länge = int(input('Gib ein wie lang as Passwort sein soll: ').strip())
    # Benutzer fragen, ob bestimmte Zeichentypen enthalten sein sollen
    include_großbuchstaben = input('Soll das Passwort Großbuchstaben enthalten (ja/nein):')
    include_ziffern = input('Soll das Passwort Ziffern enthalten (ja/nein):')
    include_sonderzeichen = input('Soll das Passwort Sonderzeichen enthalten (ja/nein):')
    if länge < 6: #überprüfen, ob die angegebene Länge gültig ist 
        print('Das Password muss mindestens 6 Zeichen lang sein! ')
        return
    
    #Zeichen definieren, die im Passwort enthalten sein können
    kleinbuchstaben = string.ascii_lowercase
    großbuchstaben = string.ascii_uppercase if include_großbuchstaben == 'ja' else''
    ziffern = string.digits if include_ziffern == 'ja' else ''
    sonderzeichen = string.punctuation if include_sonderzeichen =='ja' else''
    alle_zeichen = kleinbuchstaben + großbuchstaben + ziffern + sonderzeichen

    #Liste von Zeichen die auf jeden Fall im Passwort enthalten sein sollen
    erforderliche_zeichen = []
    if include_großbuchstaben == 'ja':
        erforderliche_zeichen.append(random.choice(großbuchstaben))
    if include_ziffern == 'ja':
        erforderliche_zeichen.append(random.choice(ziffern))
    if include_sonderzeichen == 'ja':
        erforderliche_zeichen.append(random.choice(sonderzeichen))
    
    #Berechne, wie viele Zeichnen noch fehlen
    verbleibende_länge = länge - len(erforderliche_zeichen)
    passwort = erforderliche_zeichen

    
    for _ in range(verbleibende_länge):
        zeichen = random.choice(alle_zeichen)
        passwort.append(zeichen)
    
    #Passwort durchmischen
    random.shuffle(passwort)
    fertiges_passwort = ''.join(passwort) #fügt die einzelnen Ziffern zsm

    print(f'Dein generiertes Passwort lautet: {fertiges_passwort}')

passwort_erstellen()
