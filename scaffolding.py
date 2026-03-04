# crea_sito.py - SCAFFOLDING HTML MINIMALE
# Esegui: python crea_sito.py

import os  # Serve per cartelle e file

nome = input("Nome progetto [mio-sito]: ") or "mio-sito"

# Crea tutto
os.mkdir(nome)      # Creal la cartella del progetto
os.chdir(nome)      # Entra dentro la cartella del progetto
os.mkdir("styles")  # Cartella CSS nella cartella del progetto
os.mkdir("imgs")    # Cartella immagini creata nella cartella del progetto

# Crea index.html con nome progetto
with open("index.html", "w") as f:
    # """ = testo su più righe, facile!
    f.write(f'''
<!DOCTYPE html>
<html lang="it">
<head>
    <title>{nome}</title>
    <meta charset="UTF-8" />
    <meta http-equiv="X-UA-Compatible" content="IE=edge" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <!-- Link al CSS -->
    <link rel="stylesheet" href="styles/index.css">
</head>
<body>
    <h1>Buon scaffolding!</h1>
</body>
</html>
    ''')

print("✅ Sito creato!")
print("📁 Files: index.html, styles/, imgs/")
print(f"💡 Per aprire il progetto:\ncd {nome}\ncode .")
