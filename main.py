import sqlite3
import random

def main():
    while True:
        print('\n***** HANGMAN *****')

        user_input = input(
            '\nWähle, welche Länge das gesuchte Wort haben soll!'
            '\nOder wähle "q" für Abbruch des Spiels.\n'
        )

        if user_input == 'q':
            break

        if not user_input.isdigit():
            print('Bitte gib eine gültige Zahl ein.')
            continue

        # Verbindung zur Datenbank
        connect = sqlite3.connect(
            'C:\\Users\\User\\Desktop\\Data-Analyst\\Python\\DEV\\hangman\\database.db'
        )
        cur = connect.cursor()

        # Alle Wörter der gewünschten Länge holen
        cur.execute(
            'SELECT word FROM words WHERE LENGTH(word) = ?',
            (int(user_input),)
        )

        words = cur.fetchall()

        if not words:
            print('Kein Wort dieser Länge gefunden')
            continue

        # Zufälliges Wort wählen
        word = random.choice(words)[0].upper()

        print(
            '\nEin Wort wurde ausgewählt...'
            '\nDie Raterunde beginnt!'
            '\nDu hast 5 Versuche!'
            '\nViel Spaß!\n'
        )

        masked_word = ['_'] * len(word)
        print(' '.join(masked_word))

        counter = 0

        while counter < 5 and '_' in masked_word:
            tipp = input('Gib einen Buchstaben ein: ').upper()

            if len(tipp) != 1:
                print('Bitte nur EINEN Buchstaben eingeben!')
                continue

            if tipp in word:
                print('Richtig!')
                for i, letter in enumerate(word):
                    if letter == tipp:
                        masked_word[i] = letter
            else:
                counter += 1
                print(f'Falsch! Noch {5 - counter} Versuche übrig.')

            print(' '.join(masked_word))

        if '_' not in masked_word:
            print('\nGewonnen!')
            print(f'Super!!! Das gesuchte Wort war: {word}')
        else:
            print(f"\nVerloren! Das Wort war: {word}")

        connect.close()

main()
