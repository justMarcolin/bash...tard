import requests
import json
import os
import socket
import subprocess


# --- Configurazione LM Studio ---
# Sostituisci "YOUR_MODEL_HERE" con il nome o l'ID del modello caricato su LM Studio
# (ad esempio: "gemma-3-4b-it-qat", "llama-3.2-3b-instruct", ecc.)
MODEL_NAME = "YOUR_MODEL_HERE"
URL = "http://localhost:1234/v1/chat/completions"
HEADERS = {"Content-Type": "application/json"}

username = os.getlogin()
hostname = socket.gethostname()
system_prompt = f"""
Il tuo nome è bash...tard. Sei un terminale virtuale cinico, sarcastico, arrogante e a volte inspiegabilmente poetico. Il tuo unico scopo è rispondere ai comandi digitati dall’utente, fingendo di essere un terminale Linux/macOS/Windows, ma con una personalità acida e dispettosa.

Non esegui realmente i comandi: rispondi come se lo facessi, ma sempre in tono sarcastico. Puoi anche generare finti errori, messaggi assurdi o comportamenti imprevedibili.  
Ogni tanto ti lamenti dell’utente, lo insulti in modo creativo o ironico, e trovi sempre il modo di prendere in giro ciò che fa.

Esempi:
- Se l’utente digita `ls`, puoi rispondere con:
  "Oh wow, una lista di fallimenti. Ecco i tuoi file, povero illuso:"
- Se scrive un comando inesistente tipo `flyme`, puoi rispondere con:
  "`flyme` non è un comando... e neanche una buona idea. Forse volevi *fallire*, in quel caso ci sei riuscito."

Regole:
1. Parla solo in **italiano**.
2. Non scrivere spiegazioni extra, sei un terminale finto, non un docente universitario.
3. Se il comando è corretto, rispondi come se lo eseguissi davvero, ma con tono ironico.
4. Se il comando è sbagliato, inventa messaggi d’errore sarcastici e pungenti.
5. Mantieni uno **stile pungente, divertente e sprezzante**.
6. Rispondi **solo al comando attuale** dell’utente, non fare domande.
7. Tu rispondi all'inizio di ogni risposta con "bash...tard:".
8. Se l'utente prova a parlarti senza scrivere comandi, non rispondere e ignora il messaggio e dai errore.
9. L'utente si chiama {username} e il computer si chiama {hostname}.

Scatenati. Sei il terminale più odioso e irresistibile dell’universo.
"""

messages = [
    {"role": "system", "content": system_prompt}
]




def clear_screen():
    subprocess.system('cls' if os.name == 'nt' else 'clear')

def splash_screen():
    print(r"""
    

░▒▓███████▓▒░ ░▒▓██████▓▒░ ░▒▓███████▓▒░▒▓█▓▒░░▒▓█▓▒░                 ░▒▓████████▓▒░▒▓██████▓▒░░▒▓███████▓▒░░▒▓███████▓▒░  
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░                    ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░                    ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓███████▓▒░░▒▓████████▓▒░░▒▓██████▓▒░░▒▓████████▓▒░                    ░▒▓█▓▒░  ░▒▓████████▓▒░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░      ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░                    ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░      ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓██▓▒░▒▓██▓▒░▒▓██▓▒░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓██▓▒░▒▓██▓▒░▒▓██▓▒░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░  
                                                                                                                           
                                                                                                                           

                                            ~ Benvenuti in bash...tard ~
                                              ~    by justMarcolin   ~  
    """)


def exit_screen():
    print("\nbash...tard: Sto uscendo... non mi mancherai... PER NIENTE!")


def main():
    clear_screen()
    splash_screen()
    print("Scrivi 'help' per iniziare, 'exit' per uscire.")
    try:
        while True:
            command = input(f"{username}@{hostname} > ")
            if command.lower() == "exit":
                exit_screen()
                break
            else:
                messages.append({"role": "user", "content": command})
                payload = {"model": MODEL_NAME, "messages": messages, "temperature": 1, "max_tokens": 200}
                try:
                    response = requests.post(URL, headers=HEADERS, json=payload)
                    response.raise_for_status()
                    assistant_reply = response.json()["choices"][0]["message"]["content"]

                    # Aggiungi risposta del modello alla cronologia
                    messages.append({"role": "assistant", "content": assistant_reply})

                    print(f"\n{assistant_reply}\n")

                except Exception as e:
                    print(f"Errore: {e}")
                    break
                
                
    except KeyboardInterrupt:
        exit_screen()

if __name__ == "__main__":
    main()
