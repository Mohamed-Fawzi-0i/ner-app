# Named Entity Recognition

A small Streamlit app that finds the named entities in any text you type and highlights them: people, organisations, places, dates, money and so on.

![The app after typing a sentence](screenshot.png)

## What it does

1. You type or paste some text.
2. The app runs spaCy's `en_core_web_sm` model on it.
3. `displacy` renders the same text with every entity highlighted and labelled.

`en_core_web_sm` is the small English pipeline from spaCy: about 12 MB, trained on OntoNotes 5. In one pass it does tokenisation, part-of-speech tagging, dependency parsing and named entity recognition, and it recognises 18 entity types, among them `PERSON`, `ORG`, `GPE` (countries, cities, states), `DATE`, `MONEY` and `PRODUCT`.

## Example

Input:

> Mohamed Fawzi is a machine learning engineer from Egypt. He works with Microsoft in Cairo and joined on 12 December 2026.

What the app finds:

| Entity | Type |
| --- | --- |
| Mohamed Fawzi | PERSON |
| Egypt | GPE |
| Microsoft | ORG |
| Cairo | GPE |
| 12 December 2026 | DATE |

## Install

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

The model is downloaded once (about 12 MB) and loaded from disk after that.

## Run

```bash
streamlit run ner.py
```

Streamlit prints a local address; open it in the browser, paste a sentence in the text box and the highlighted text appears under it.

## License

MIT, see [LICENSE](LICENSE).
