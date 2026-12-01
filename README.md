# Arabic Labor Law RAG

A question-answering assistant over the Saudi Labor Law (نظام العمل السعودي). Ask a question in Arabic, get an answer that comes only from the law's text, with the articles it used shown under the answer. If the law does not cover the question, it says so.

![Screenshot of the app](docs/screenshot.jpeg)

## How it works

1. **Split**: the law page is split into articles (`src/splitlaw.py`). Articles are numbered from their own headings, not by a counter.
2. **Normalize**: Arabic text is cleaned (diacritics and tatweel removed, أ/إ/آ unified, ى to ي) so spelling variants match (`src/normalize.py`). The original text is kept for display.
3. **Chunk**: each article is cut into chunks of 800 characters with 100 overlap (`src/chunk.py`).
4. **Embed**: chunks are embedded with `paraphrase-multilingual-MiniLM-L12-v2` (sentence-transformers, runs on CPU) (`src/embed.py`).
5. **Retrieve**: hybrid score = embedding similarity + keyword match (with an Arabic stopword list). The neighbors of the top chunks are added for context.
6. **Generate**: the retrieved text goes to a Gemini model with the instruction to answer only from these texts, cite the article, and say "not found" otherwise (`src/rag.py`).
7. **UI**: Streamlit page with RTL layout, Cairo font, question history, and a collapsible sources list (`src/app.py`).

## Run it

Requires Python 3.10+.

```bash
git clone <this repo>
cd arabic-labor-law-rag
python -m venv .venv
.venv\Scripts\activate          # Windows (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt

cp .env.example .env            # then put your key in LLM_API_KEY
# or: set GEMINI_API_KEY=your_key   (Windows cmd)
```

Build the data (the law text is not in this repo, see "Data" below):

```bash
python src/fetch_law.py
python src/splitlaw.py
python src/normalize.py
python src/chunk.py
python src/embed.py
```

Start the app:

```bash
streamlit run src/app.py
```

Run the tests:

```bash
pytest
```

## Data

The law text comes from the Saudi Bureau of Experts page (laws.boe.gov.sa, Saudi Labor Law). The site's terms-of-use page was not reachable, so **the law text is not committed**. `fetch_law.py` downloads it for local use and `data/` is git-ignored. Check that the page includes the latest amendments before relying on any answer.

## Evaluation

Tested on a set of Arabic questions with known answers, including questions the law does not cover. See [`docs/test_questions.md`](docs/test_questions.md).

Result: **15 of 15 answered correctly** (manual check by the author, Dec 1, 2026).

## Limits

- Chunks are cut at fixed character counts, so a cut can land mid-sentence. Sentence-boundary chunking is a planned fix.
- The sources list shows every retrieved article, not only the ones the answer used.
- Uses the Gemini free tier: rate limits apply, and Google may use submitted text to improve its products. Only public law text is sent.
- This is a study project. It is not legal advice.

## Stack

Python, sentence-transformers, NumPy, Google Gemini (google-genai), Streamlit, BeautifulSoup, pytest, ruff.
