# Hamshahri Persian Gulf News Dataset

## 1. Project Overview

This project collects news articles from the Persian Gulf section of Hamshahri Online and applies Information Retrieval (IR) techniques to the extracted dataset.

The project consists of two main parts:

1. Web crawling and news extraction.
2. Implementation of Information Retrieval exercises and document retrieval methods.

## 2. Data Source

- **Website:** [Hamshahri Online](https://www.hamshahrionline.ir/)
- **Category:** World → Persian Gulf
- **Category URL:** https://www.hamshahrionline.ir/service/world/persiangulf
- **Archive URL:** https://www.hamshahrionline.ir/archive?tp=57

## 3. Dataset Information

A total of **451 unique news articles** were collected from the Persian Gulf archive.

Each document contains the following fields:

| Field | Description |
|---|---|
| `title` | News article title |
| `content` | Full news article text |
| `tags` | Article tags |
| `published_at` | Publication date and time |
| `url` | Original article URL |

The collected articles are exported in JSON and Excel formats.

## 4. Project Structure

```text
hamshahri-persian-gulf/
├── data/
│   └── processed/
│       ├── hamshahri_persian_gulf.json
│       └── hamshahri_persian_gulf.xlsx
├── src/
│   ├── analysis/
│   │   ├── common.py
│   │   ├── preprocessing.py
│   │   ├── exercise_01.py
│   │   ├── exercise_02.py
│   │   ├── exercise_03.py
│   │   ├── exercise_04.py
│   │   ├── exercise_05.py
│   │   ├── exercise_06.py
│   │   ├── exercise_07.py
│   │   ├── inverted_index.py
│   │   ├── tfidf.py
│   │   ├── cosine_similarity.py
│   │   ├── fast_retrieval.py
│   │   ├── thresholded_retrieval.py
│   │   ├── evaluation.py
│   │   └── __init__.py
│   ├── crawler.py
│   ├── scraper.py
│   ├── exporter.py
│   └── __init__.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

The dataset files are generated when the crawler is executed and are excluded from Git tracking.

## 5. Technologies Used

- Python
- Requests
- BeautifulSoup4
- lxml
- Pandas
- OpenPyXL
- NumPy
- NLTK (Porter Stemmer and WordNet Lemmatizer)

## 6. Installation

Clone the repository:

```bash
git clone git@github.com:GhazalRezaei8387/hamshahri-persian-gulf.git
cd hamshahri-persian-gulf
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Download the WordNet corpus required by NLTK:

```bash
python -m nltk.downloader wordnet
```

## 7. Data Collection

Run the main program:

```bash
python main.py
```

The program performs the following steps:

1. Crawls the Persian Gulf news archive.
2. Collects unique article URLs.
3. Extracts article titles, content, tags, publication dates, and URLs.
4. Exports the collected articles into JSON and Excel files.

Generated files are saved in:

```text
data/processed/
```

Output files:

- `hamshahri_persian_gulf.json`
- `hamshahri_persian_gulf.xlsx`

## 8. Information Retrieval Exercises

The extracted news dataset is used to implement the following exercises.

### Assignment 1: Basic Information Retrieval Concepts

| Exercise | Description |
|---|---|
| 1 | Term-Document Incidence Matrix |
| 2 | Boolean Retrieval (AND, OR, NOT) |
| 3 | Tokenization and Stopword Removal |
| 4 | Stemming and Lemmatization |
| 5 | Positional Index and NEAR Search |
| 6 | Edit Distance using Dynamic Programming |
| 7 | Spelling Correction |

### Assignment 2: Information Retrieval System

The following components implement a document retrieval system:

- Text preprocessing
- Inverted Index construction
- TF-IDF weighting
- Cosine Similarity retrieval
- Fast Retrieval using an inverted index
- Thresholded Retrieval
- Evaluation metrics

## 9. Text Preprocessing

The preprocessing pipeline includes:

- Persian character normalization
- Tokenization
- Stopword removal

Persian and English text processing are supported.

For stemming and lemmatization:

- Persian words are processed using a rule-based approach.
- English words are processed using NLTK's Porter Stemmer and WordNet Lemmatizer.

## 10. Retrieval Methods

### Inverted Index

Builds an index that maps each term to the documents containing it and stores the term frequency in each document.

### TF-IDF

Calculates term weights using Term Frequency (TF) and Inverse Document Frequency (IDF).

The implemented formulas are:

- TF: Raw term frequency.
- IDF: Natural logarithm of the total number of documents divided by the document frequency.

\[
IDF(t)=\log\left(\frac{N}{df(t)}\right)
\]

### Cosine Similarity

Calculates document relevance scores based on query terms and TF-IDF weights, then ranks the retrieved documents.

### Fast Retrieval

Uses the inverted index to identify candidate documents and calculates their scores using query-term postings. The implementation uses `heapq.nlargest` to retrieve the top-ranked documents efficiently.

### Thresholded Retrieval

Filters query terms based on their IDF values using a threshold parameter (tau).

Only terms whose IDF values meet the specified threshold are considered for retrieval and scoring.

## 11. Evaluation

The project implements the following evaluation metrics:

- Precision@K
- Average Precision (AP)
- Mean Average Precision (MAP)

Numerical evaluation requires relevance judgments that identify which documents are relevant to each query.

Since a ground-truth relevance dataset is not available for the collected Hamshahri articles, no numerical Precision@K or MAP results are reported.

## 12. Data Validation

The extracted dataset was validated with the following results:

| Validation | Result |
|---|---:|
| Total records | 451 |
| Missing titles | 0 |
| Missing content | 0 |
| Missing tags | 0 |
| Missing publication dates | 0 |
| Missing URLs | 0 |
| Duplicate URLs | 0 |

## 13. Output Files

The crawler generates the following files:

- `hamshahri_persian_gulf.json`
- `hamshahri_persian_gulf.xlsx`

Both files are saved in `data/processed/`.

Generated datasets are excluded from Git tracking.

## 14. Project Status

**Completed:**

- News crawling and extraction
- Dataset validation
- JSON and Excel export
- Persian and English text preprocessing
- Term-Document Incidence Matrix
- Boolean Retrieval
- Stemming and Lemmatization
- Positional Index and NEAR Search
- Edit Distance
- Spelling Correction
- Inverted Index
- TF-IDF weighting
- Cosine Similarity retrieval
- Fast Retrieval
- Thresholded Retrieval
- Evaluation metric functions
