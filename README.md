# Skip-Gram Word2Vec on Code-Switched Telugu-English Text

An accessible NLP project that trains a Skip-Gram Word2Vec model on real-world code-switched Telugu-English YouTube comments. Covers data collection, multilingual text preprocessing, embedding training, and 2D visualization.

---

## What is Code-Switching?

Code-switching is the practice of alternating between two or more languages in a single conversation — extremely common in everyday speech across South Asia. Telugu-English code-switching ("Tenglish") appears heavily in YouTube comments on Telugu content, where users mix Telugu words, romanized Telugu, and English fluidly in the same sentence.

Standard NLP tools are built for monolingual text. This project demonstrates how Skip-Gram Word2Vec handles this messy, underrepresented multilingual setting.

---

## Project Structure

```
telugu-english-skipgram/
│
├── data/
│   ├── comments.txt            # Raw scraped YouTube comments
│   └── cleaned_comments.txt    # Preprocessed, tokenized comments
│
├── notebooks/
│   ├── 01_scrape_comments.ipynb    # Interactive scraping walkthrough
│   ├── 02_train_skipgram.ipynb     # Preprocessing + training walkthrough
│   └── 03_tutorial.ipynb           # Beginner-friendly end-to-end tutorial
│
├── src/                        # Reusable scripts — can be run without notebooks
│   ├── scrape.py               # Scrape comments from YouTube
│   ├── preprocess.py           # Clean and tokenize raw comments
│   ├── train.py                # Train Skip-Gram Word2Vec model
│   └── visualize.py            # PCA embedding visualization
│
├── model/
│   └── telugu_english_skipgram.model   # Trained Gensim Word2Vec model
│
├── images/                     # Icons used in the tutorial notebook
├── Dockerfile                  # Docker environment for reproducible execution
├── requirements.txt
└── .gitignore
```

### Notebooks vs `src/`

All logic (scraping, preprocessing, training, visualization) lives in `src/`. The notebooks import from `src/` and add explanation, output, and visualizations on top.

This means you can run the full pipeline from the command line without opening a notebook, and changing a parameter in `src/` takes effect everywhere automatically.

---

## How to Run

### Option A — Docker (recommended, no setup required)

```bash
docker build -t telugu-english-skipgram .
docker run -it -p 7777:9999 -v "$PWD:/app/" telugu-english-skipgram
```

Then open [localhost:7777](http://localhost:7777) in your browser to access Jupyter and explore the notebooks.

---

### Option B — Local Python

**Prerequisites:** Python 3.10+

**Step 1 — Install dependencies**

```bash
pip3 install -r requirements.txt
```

**Step 2 — Scrape YouTube comments**

```bash
python3 src/scrape.py
# writes → data/comments.txt
```

Skip this if `data/comments.txt` already exists.

**Step 3 — Preprocess comments**

```bash
python3 src/preprocess.py
# reads  data/comments.txt
# writes data/cleaned_comments.txt
```

**Step 4 — Train the Skip-Gram model**

```bash
python3 src/train.py
# reads  data/cleaned_comments.txt
# writes model/telugu_english_skipgram.model
```

Optional flags:
```bash
python3 src/train.py --vector-size 200 --window 7 --epochs 20
```

**Step 5 — Visualize word embeddings**

```bash
# Single word
python3 src/visualize.py --word super

# Multiple words
python3 src/visualize.py --words skit cinema enti repu super

# Save plots to disk instead of displaying
python3 src/visualize.py --words enti super --save-dir reports/figures/
```

**Step 6 — (Optional) Explore notebooks**

```bash
pip3 install jupyter
jupyter notebook notebooks/
```

| Notebook | What it covers |
|---|---|
| `01_scrape_comments.ipynb` | YouTube scraping, inspecting raw output |
| `02_train_skipgram.ipynb` | Preprocessing steps, training, saving the model |
| `03_tutorial.ipynb` | Beginner-friendly end-to-end tutorial with explanation |

---

## Model Details

| Parameter | Value |
|---|---|
| Architecture | Skip-Gram (sg=1) |
| Vector size | 100 |
| Window size | 5 |
| Min word count | 2 |
| Epochs | 10 |
| Library | Gensim 4.3.3 |

**Corpus:** ~30 Telugu YouTube videos covering music, comedy, and vlogs — chosen to maximize vocabulary diversity across both Telugu and English words.

**Preprocessing steps:** emoji removal (unicode ranges + manual list), URL/mention/hashtag removal, punctuation and digit stripping, lowercasing, NLTK word tokenization.

---

## Example Output

```
Words most similar to 'super':
  bagunnaaru: 0.8821
  nice: 0.8743
  excellent: 0.8612
  mast: 0.8401
  🔥: 0.8199

Words most similar to 'enti':
  emundi: 0.9102
  ela: 0.8954
  cheppandi: 0.8811
  emo: 0.8734
  enduku: 0.8601
```

The model captures semantic similarity across both Telugu and English words, learning that Telugu words like `enti` ("what is it") cluster near other interrogative Telugu words, while English loanwords like `super` cluster near Telugu equivalents of praise.

---

## Why Telugu-English?

Telugu is spoken by ~85 million people but is heavily underrepresented in NLP research. Code-switched Telugu-English text from social media is even less studied. This project is aimed at:

- Demonstrating Skip-Gram behavior on non-standard multilingual input
- Building a beginner-accessible resource for South Asian NLP
- Showing how real-world informal text differs from clean benchmark datasets

---

## References

- [Skip-Gram Word2Vec explained](https://leshem-ido.medium.com/skip-gram-word2vec-algorithm-explained-85cd67a45ffa)
- [Gensim Word2Vec documentation](https://radimrehurek.com/gensim/models/word2vec.html)
- [Live tutorial website](https://ankithanamala.github.io/LING539-project-AnkithaNamala/)
