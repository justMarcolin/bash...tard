# bash...tard ~ Terminale Ironico & Cinico

> *"Oh wow, una lista di fallimenti. Ecco i tuoi file, povero illuso..."*

**bash...tard** è una CLI interattiva che simula un terminale virtuale sarcastico e cinico. Ogni comando inserito viene inviato a un LLM locale tramite **LM Studio**, che genera una risposta fingendo di eseguirlo, commentandolo con sarcasmo o inventando messaggi d'errore volutamente assurdi.

Il progetto nasce come esperimento personale per esplorare l'utilizzo di modelli linguistici eseguiti in locale all'interno di un'applicazione da riga di comando. Non è da intendere come un vero e proprio programma utile e completo ma solo come "demo tecnica" didattica.

## 💡 Caratteristiche

* Terminale interattivo con risposte generate da un LLM.
* Compatibile con qualsiasi modello supportato da LM Studio.
* Funziona completamente in locale.
* Richiede solo Python e la libreria `requests`.

---

## 🚀 Requisiti

* Python 3.8 o superiore
* LM Studio installato
* Un modello scaricato e caricato in LM Studio (ad esempio Gemma, Llama, Mistral, ecc.)

---

## 💻 Installazione 

### 1. Clona la repository

```bash
git clone https://github.com/justMarcolin/bash...tard.git
cd bash...tard
```

### 2. Installa le dipendenze

```bash
pip install requests
```

---

## 🛠️ Configurazione

### 1. Avvia LM Studio

* Apri LM Studio.
* Carica il modello che desideri utilizzare.
* Apri la scheda **Developer**.
* Avvia il server API (porta predefinita `1234`).

### 2. Configura `main.py`

Apri `main.py` e modifica questa sezione:

```python
MODEL_NAME = "YOUR_MODEL_HERE"
URL = "http://localhost:1234/v1/chat/completions"
HEADERS = {"Content-Type": "application/json"}
```

Sostituisci:

* `MODEL_NAME` con l'identificatore del modello caricato in LM Studio.
* `URL` solo se utilizzi una porta o un indirizzo differente da quello predefinito.

---

## Utilizzo

### Windows

```cmd
bash...tard.bat
```

oppure

```cmd
python main.py
```

### Linux / macOS

```bash
python3 main.py
```

---

## Comandi disponibili

| Comando | Descrizione                        |
| ------- | ---------------------------------- |
| `help`  | Mostra le informazioni principali. |
| `exit`  | Termina la sessione.               |

Qualsiasi altro comando verrà interpretato dal modello, che risponderà nel tipico stile di **bash...tard**.

---

## ❓Come funziona

L'applicazione non esegue realmente i comandi inseriti.

Ogni input viene inviato al server OpenAI-compatible di LM Studio, che genera una risposta coerente con il personaggio del terminale: sarcastico, cinico e leggermente offensivo. Anche un semplice `ls`, `dir` o una parola casuale può trasformarsi in una risposta completamente inventata.

---

## 📝 Informazioni sul progetto

Questo progetto è stato sviluppato come esperimento personale per approfondire l'integrazione di modelli linguistici locali tramite le API OpenAI-compatible offerte da LM Studio in Python.

L'obiettivo del progetto è puramente didattico.

---

## 📃 Licenza

Questo progetto è distribuito con licenza **MIT**.

