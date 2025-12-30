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
