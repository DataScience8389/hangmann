import sqlite3

def main():
    print('***** WORT HINZUFÜGEN *****')
    '''
    Das Programm speichert Wörter in die Datenbank
    '''

    while True:
        new_word = input(
            '\nGib ein neues Wort ein (oder "q" zum Beenden): '
        )

        if new_word.lower() == 'q':
            print('Programm beendet.')
            break

        # Leerzeichen vorne und hinten entfernen
        new_word = new_word.strip()

        # Prüfen ob Eingabe gültig ist
        if not new_word.isalpha():
            print('Bitte nur Buchstaben verwenden!')
            continue

        # Wörter werden in Großbuchstaben umgewandelt
        new_word = new_word.upper()

        word_length = len(new_word)

        try:
            # Verbindung zur Datenbank herstellen
            connect = sqlite3.connect(
                'C:\\Users\\User\\Desktop\\Data-Analyst\\Python\\DEV\\hangman\\database.db'
            )
            cur = connect.cursor()

            # Wort + Länge einfügen
            cur.execute(
                'INSERT INTO words (word, letters) VALUES (?, ?)',
                (new_word, word_length)
            )

            connect.commit()
            print(f'"{new_word}" wurde erfolgreich gespeichert!')

            # Fehlerbehandlung
        except sqlite3.Error as e:
            print('Fehler beim Speichern:', e)

        finally:
            connect.close()

# wird ausgeführt
if __name__ == '__main__':
    main()
