# Benign Downloader Example

Questo repository contiene un esempio sicuro e didattico che mostra come scaricare file su disco con il consenso esplicito dell'utente. NON esegue alcun codice scaricato.

- `benign_generator.py`: modulo principale con `safe_generate()`
- `cli_safe.py`: CLI minimale per chiamare il downloader
- `tests/run_tests.py`: test locale che avvia un server HTTP per verificare il comportamento

Eseguire il test:

```bash
python3 tests/run_tests.py
```

Esempio CLI:

```bash
python3 cli_safe.py --frontfile https://example.com/file.txt --backfile https://example.com/other.bin --name demo
```

Istruzioni PyInstaller (legittime):

1. Installare PyInstaller: `pip install pyinstaller`
2. Per creare un eseguibile a finestra (senza console):

```bash
pyinstaller --onefile --noconsole cli_safe.py
```

Nota: usalo solo per pacchetti legittimi e firmati. Non distribuire software che esegue operazioni dell'utente senza consenso.



Cosa fa il programma:
Scarica due file da URL e li salva in una cartella locale. NON esegue codice. Richiede il tuo consenso prima di scaricare. Include verifica hash opzionale.

Comandi completi per Kali Linux:

# 1. Scarica il progetto da GitHub
git clone https://github.com/carosello75/Troyan_Laboratory_Local.git
cd Troyan_Laboratory_Local

# 2. Crea ambiente virtuale Python
python3 -m venv .venv
source .venv/bin/activate

# 3. Installa dipendenze
pip install --upgrade pip
pip install -r requirements.txt

# 4. Esegui il test locale (verifica tutto funziona)
python3 tests/run_tests.py

# 5. Usa il programma — downloader con consenso
python3 cli_safe.py \
  --frontfile https://example.com/file.txt \
  --backfile https://example.com/other.bin \
  --name demo
# Ti chiede: "Do you consent to download...? [y/N]:"
# Digita "y" e i file vengono scaricati in una cartella temporanea

# 6. (Opzionale) Crea un eseguibile Linux
chmod +x build.sh
./build.sh
# Output: dist/safe_downloader (eseguibile standalone)

# 7. Esegui l'eseguibile
./dist/safe_downloader \
  --frontfile https://example.com/file.txt \
  --backfile https://example.com/other.bin \
  --name demo

  Opzioni CLI:


--frontfile URL    (obbligatorio) URL del primo file
--backfile URL     (obbligatorio) URL del secondo file
--name NOME        (obbligatorio) nome della cartella output
--zip              (opzionale) crea un .zip dei file scaricati
--no-consent       (opzionale) disabilita la richiesta di consenso (usare con cautela)
--verify-front HASH (opzionale) verifica SHA256 del primo file
--verify-back HASH  (opzionale) verifica SHA256 del secondo file

python3 cli_safe.py \
  --frontfile https://www.w3schools.com/html/pic_trulli.jpg \
  --backfile https://www.w3schools.com/css/img_5terre.jpg \
  --name test_images \
  --zip

Ti verrà chiesto il consenso, scarica le immagini in una cartella temporanea e crea test_images.zip.

Pronto a provare?

  
