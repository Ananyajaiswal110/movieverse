# 🎬 MovieVerse

A content-based movie recommendation web app. Pick a movie you like, and MovieVerse finds the 10 most similar titles using cosine similarity over a CountVectorizer-encoded feature space (genres, keywords, cast, and crew).

**[Live Demo](#)** *(replace with your deployed Streamlit URL, or delete this line if not deployed yet)*

![MovieVerse screenshot](docs/screenshot.png)
*(add a screenshot to a `docs/` folder and point this at it — see "Adding a screenshot" below)*

---

## ✨ Features

- 🔎 Search and select any movie from a database of ~4,800 titles
- 🍿 Get 10 similar movie recommendations ranked by similarity score
- 🎭 View genre, overview, and other available details for the selected movie
- 🎨 Custom dark-themed UI built with Streamlit + CSS

## 🧠 How It Works

MovieVerse uses **content-based filtering**:

1. Each movie's genres, keywords, cast, and crew are combined into a single "tags" string.
2. `CountVectorizer` converts these tags into numeric feature vectors.
3. **Cosine similarity** is computed between every pair of movies, producing a similarity matrix.
4. When you pick a movie, the app looks up its row in that matrix and returns the highest-scoring matches.

## 🛠️ Tech Stack

| Layer | Tool |
|---|---|
| UI | [Streamlit](https://streamlit.io/) |
| Data processing | [Pandas](https://pandas.pydata.org/) |
| Vectorization & similarity | [scikit-learn](https://scikit-learn.org/) (used to build the model — see `movie_rec.ipynb`) |
| Data source | [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) |

## 🚀 Running Locally

```bash
# 1. Clone the repo
git clone https://github.com/Ananyajaiswal110/movieverse.git
cd movieverse

# 2. (Recommended) create a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`.

> **Note:** This repo uses [Git LFS](https://git-lfs.com/) to store `similarity.pkl` (~184MB). Make sure you have Git LFS installed before cloning, or run `git lfs pull` after cloning if the file looks like a small text pointer instead of the real data.

## 📁 Project Structure

```
movieverse/
├── app.py                        # Streamlit app
├── movie_rec.ipynb               # Notebook: builds movies.pkl & similarity.pkl from raw data
├── movies.pkl                    # Preprocessed movie metadata
├── similarity.pkl                # Precomputed cosine similarity matrix
├── data/
│   ├── tmdb_5000_movies.csv      # Raw dataset
│   └── tmdb_5000_credits.csv     # Raw dataset
├── requirements.txt
└── README.md
```

## 📸 Adding a Screenshot

1. Run the app locally and take a screenshot.
2. Create a `docs/` folder in the repo and save it as `docs/screenshot.png`.
3. Commit and push — the image at the top of this README will pick it up automatically.

## 🗺️ Roadmap / Ideas

- [ ] Add movie posters (via TMDB API)
- [ ] Add rating, release date, and runtime (not present in the current dataset)
- [ ] Deploy to Streamlit Community Cloud
- [ ] Add a "why this was recommended" explanation per result

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## 🙏 Acknowledgements

- Dataset: [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) on Kaggle
- Built with [Streamlit](https://streamlit.io/)
