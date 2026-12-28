# PsyMa

Laboratorio narrativo per personaggi di finzione, indipendente dal romanzo TVVS. Interfaccia HTML/JavaScript priva di dipendenze esterne, eseguibile offline o con Streamlit. I dati sono conservati nel browser ed esportabili/ripristinabili come JSON.

## Avvio

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Per Streamlit Community Cloud, selezionare il repository PsyMa, branch principale e file di avvio **app.py**. Non sono necessari segreti/API key.

Versione web: aprire direttamente `web/index.html` in un browser moderno.

## Funzioni

- Ingresso: quattro risultati Numerologia (consonanti, vocali, totale, data); output MaYi in testo o JSON, punteggi degli elementi e dominante.
- Confronto: nove assi narrativi con valori distinti N/M inseriti dall'autore, media e divergenza; non sono punteggi psicometrici.
- Regolazione cognitiva: indicatori descrittivi separati, non diagnostici.
- Profilo corporeo e medico: corrispondenze simboliche MaYi, note anamnestiche, zone per età e traiettoria della salute narrativa.
- Cronologia: interpolazione tra tappe definite oppure oscillazioni periodiche riproducibili, calendario giornaliero, riproduzione automatica e annotazioni.
- Rami rari: eventuale snodo di finzione di violenza letale isolata/ricorrente, probabilità narrativa indipendente dagli altri indicatori. Solo etichette generali della tassonomia VxU; nessuna modalità o data dei delitti, nessuna previsione di violenza reale.
- Importazione/esportazione JSON, compatibile tra HTML, sito e Streamlit.

## Limiti

Numerologia e MaYi sono input simbolici dell'autore; non hanno capacità diagnostica o predittiva. Il software non ricava patologie, ADHD, autismo o criminalità da nome, data di nascita, elemento o aspetto. Le corrispondenze mediche sono tradizionali e sono separate dall'anamnesi inventata. I punteggi psicologici sono inseriti dall'autore; non esiste ancora un adattatore automatico che traduca le interpretazioni testuali in assi, né un collegamento API alle app Streamlit dell'autore.

## Test

```bash
python -m py_compile app.py
python tests/check_source.py
```

Preparato per Streamlit Community Cloud. L'app non invia il contenuto dei profili a server di terze parti.
