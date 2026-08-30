import streamlit as st
import pickle
import pandas as pd
import textwrap
from html import escape


def render_html(text):
    """
    st.markdown(..., unsafe_allow_html=True) uses a Markdown parser, not a
    raw HTML renderer. A blank line inside a multi-line HTML string ends the
    HTML block early, and any indented (4+ space) line after that gets
    reinterpreted as a Markdown code block instead of being rendered as
    HTML - which is what caused tags like <div class="hero-title"> to show
    up as literal text on the page instead of being styled.

    This strips blank lines and leading whitespace from every line so the
    whole snippet stays one continuous HTML block, then renders it.
    """
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    st.markdown("\n".join(lines), unsafe_allow_html=True)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="MovieVerse",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(textwrap.dedent("""
<style>

    /* ---------- GLOBAL ---------- */

    .stApp {
        background:
            radial-gradient(
                circle at 15% 10%,
                rgba(88, 28, 135, 0.22),
                transparent 30%
            ),
            radial-gradient(
                circle at 85% 15%,
                rgba(190, 24, 93, 0.18),
                transparent 30%
            ),
            #090a0f;
        color: #f5f5f5;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }


    /* ---------- SIDEBAR ---------- */

    section[data-testid="stSidebar"] {
        background: #0e0f15;
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 2rem;
    }

    .sidebar-logo {
        font-size: 30px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .sidebar-subtitle {
        color: #a5a5b0;
        font-size: 15px;
        margin-bottom: 35px;
    }

    .sidebar-section {
        border-top: 1px solid rgba(255,255,255,0.10);
        padding-top: 25px;
        margin-top: 25px;
    }

    .sidebar-heading {
        font-size: 20px;
        font-weight: 700;
        margin-bottom: 15px;
    }

    .sidebar-text {
        color: #c4c4ce;
        line-height: 1.7;
        font-size: 14px;
    }


    /* ---------- HERO ---------- */

    .hero {
        background:
            linear-gradient(
                135deg,
                rgba(124,58,237,0.25),
                rgba(219,39,119,0.16)
            );
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 24px;
        padding: 42px 35px;
        margin-bottom: 40px;
        text-align: center;
        box-shadow: 0 15px 50px rgba(0,0,0,0.25);
    }

    .hero-title {
        font-size: 46px;
        font-weight: 850;
        letter-spacing: -1px;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        color: #b8b8c5;
        font-size: 18px;
    }


    /* ---------- SECTION HEADINGS ---------- */

    .section-title {
        font-size: 30px;
        font-weight: 800;
        margin-top: 25px;
        margin-bottom: 18px;
    }


    /* ---------- MOVIE CARD ---------- */

    .movie-card {
        background: linear-gradient(
            145deg,
            #171820,
            #101116
        );

        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 22px;

        padding: 30px;

        margin-top: 10px;
        margin-bottom: 20px;

        box-shadow:
            0 15px 40px rgba(0,0,0,0.25);

        min-height: 300px;
    }

    .movie-title {
        font-size: 34px;
        font-weight: 800;
        margin-bottom: 20px;
        color: #ffffff;
    }

    .movie-overview {
        color: #c7c7d0;
        line-height: 1.75;
        font-size: 15px;
        margin-top: 20px;
    }


    /* ---------- INFO BOX ---------- */

    .info-box {
        background: #171820;
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 20px;
        margin-bottom: 14px;
    }

    .info-label {
        color: #888896;
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 7px;
    }

    .info-value {
        color: #f5f5f7;
        font-size: 16px;
        font-weight: 600;
        line-height: 1.5;
    }


    /* ---------- RECOMMENDATION CARD ---------- */

    .recommendation-card {
        background: linear-gradient(
            145deg,
            #171820,
            #101116
        );

        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 16px;

        padding: 18px 20px;

        margin-bottom: 12px;

        transition: 0.2s;
    }

    .recommendation-card:hover {
        border-color: rgba(168,85,247,0.6);
        transform: translateY(-2px);
    }

    .recommendation-number {
        color: #a855f7;
        font-weight: 800;
        margin-right: 10px;
    }

    .recommendation-title {
        color: white;
        font-weight: 650;
        font-size: 16px;
    }


    /* ---------- BUTTON ---------- */

    div.stButton > button {
        width: 100%;
        border-radius: 12px;
        border: 1px solid rgba(168,85,247,0.4);
        background: linear-gradient(
            135deg,
            #7c3aed,
            #db2777
        );
        color: white;
        font-weight: 700;
        padding: 12px;
    }

    div.stButton > button:hover {
        border-color: white;
        color: white;
    }


    /* ---------- SELECT BOX ---------- */

    div[data-baseweb="select"] > div {
        background-color: #20212a;
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.08);
    }


    /* ---------- FOOTER ---------- */

    .footer {
        text-align: center;
        color: #777783;
        font-size: 13px;
        padding-top: 45px;
        border-top: 1px solid rgba(255,255,255,0.08);
        margin-top: 50px;
    }

</style>
"""), unsafe_allow_html=True)


# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():

    with open("movies.pkl", "rb") as file:
        movies = pickle.load(file)

    with open("similarity.pkl", "rb") as file:
        similarity = pickle.load(file)

    return movies, similarity


movies, similarity = load_model()


# ============================================================
# HELPER FUNCTION
# ============================================================

def get_value(row, column, default="Not available"):

    if column not in row.index:
        return default

    value = row[column]

    # Handle lists
    if isinstance(value, list):

        if len(value) == 0:
            return default

        return ", ".join(str(x) for x in value)


    # Handle numpy arrays / pandas Series
    if hasattr(value, "tolist"):

        try:
            value = value.tolist()

            if isinstance(value, list):

                if len(value) == 0:
                    return default

                return ", ".join(str(x) for x in value)

        except Exception:
            pass


    # Handle missing values safely
    try:

        if pd.isna(value):

            return default

    except (ValueError, TypeError):

        pass


    return str(value)


# ============================================================
# RECOMMENDATION FUNCTION
# ============================================================

def recommend(index):
    """index: positional row index into `movies` for the selected movie."""

    if index is None or index < 0 or index >= len(movies):
        return []

    # Get similarity scores
    distances = similarity[index]

    # Sort by similarity
    movie_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )

    # Remove selected movie
    movie_list = movie_list[1:11]

    recommendations = []

    for i, score in movie_list:

        title = movies.iloc[i]["title"]

        recommendations.append({
            "title": title,
            "score": float(score)
        })

    return recommendations


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-logo">🎬 MovieVerse</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">'
        'Find your next favorite movie.'
        '</div>',
        unsafe_allow_html=True
    )


    st.markdown(
        '<div class="sidebar-section">'
        '<div class="sidebar-heading">🧠 How it works</div>'
        '<div class="sidebar-text">'
        'MovieVerse uses <b>content-based filtering</b> '
        'to find movies similar to the movie you select.'
        '<br><br>'
        'The model compares movie information such as:'
        '<br><br>'
        '🎭 Genres'
        '<br>🔑 Keywords'
        '<br>👥 Cast'
        '<br>🎥 Crew'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )


    st.markdown(
        '<div class="sidebar-section">'
        '<div class="sidebar-heading">📊 Model</div>'
        '<div class="sidebar-text">'
        '<b>Algorithm:</b> Content-Based Filtering'
        '<br><br>'
        '<b>Vectorization:</b> CountVectorizer'
        '<br><br>'
        '<b>Similarity:</b> Cosine Similarity'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# HERO
# ============================================================

render_html("""
<div class="hero">
    <div class="hero-title">
        🎬 MovieVerse
    </div>
    <div class="hero-subtitle">
        Discover your next favorite movie
    </div>
</div>
""")


# ============================================================
# MOVIE SELECTION
# ============================================================

st.markdown(
    '<div class="section-title">🔎 Find a Movie</div>',
    unsafe_allow_html=True
)

# Build the dropdown from row position, not title text, so that
# duplicate titles (e.g. two movies both called "Batman") stay
# distinguishable and unambiguous throughout the rest of the app.
valid_movies = movies[movies["title"].notna()].copy()
valid_movies["title"] = valid_movies["title"].astype(str)

# Disambiguate duplicate titles in the dropdown label only.
title_counts = valid_movies["title"].value_counts()
release_year = valid_movies["release_date"].astype(str).str[:4] if "release_date" in valid_movies.columns else None

def make_label(row):
    title = row["title"]
    if title_counts.get(title, 1) > 1:
        year = None
        if release_year is not None:
            y = release_year.loc[row.name]
            if y and y not in ("N/A", "NaT", "nan"):
                year = y
        return f"{title} ({year})" if year else f"{title} [#{row.name}]"
    return title

valid_movies["_label"] = valid_movies.apply(make_label, axis=1)

selected_index = st.selectbox(
    "Select a movie",
    options=valid_movies.index.tolist(),
    format_func=lambda idx: valid_movies.loc[idx, "_label"]
)

selected_movie = valid_movies.loc[selected_index, "title"]


# ============================================================
# SELECTED MOVIE
# ============================================================

if selected_index is not None:

    selected_row = movies.loc[selected_index]


    st.markdown(
        '<div class="section-title">🎬 Selected Movie</div>',
        unsafe_allow_html=True
    )


    # Two-column movie information layout
    left, right = st.columns([2.2, 1])


    # --------------------------------------------------------
    # LEFT SIDE
    # --------------------------------------------------------

    with left:

        render_html(f"""
            <div class="movie-card">
                <div class="movie-title">
                    {escape(str(selected_movie))}
                </div>
                <div class="movie-overview">
                    <b>Overview</b>
                    <br><br>
                    {escape(get_value(selected_row, "overview"))}
                </div>
            </div>
            """)


    # --------------------------------------------------------
    # RIGHT SIDE
    # --------------------------------------------------------

    with right:

        # Only render an info box when the underlying column actually
        # exists and has a real value for this movie. The source data
        # for this app doesn't include rating/release date/runtime, so
        # those boxes are skipped instead of showing a row of "N/A".
        info_fields = [
            ("⭐ Rating", "vote_average", ""),
            ("📅 Release Date", "release_date", ""),
            ("🎭 Genres", "genres", ""),
            ("⏱ Runtime", "runtime", " min"),
        ]

        any_info_shown = False

        for label, column, suffix in info_fields:

            value = get_value(selected_row, column, default=None)

            if value is None:
                continue

            any_info_shown = True

            render_html(f"""
                <div class="info-box">
                    <div class="info-label">
                        {label}
                    </div>
                    <div class="info-value">
                        {escape(str(value))}{suffix}
                    </div>
                </div>
                """)

        if not any_info_shown:
            st.markdown(
                '<div class="info-box">'
                '<div class="info-value">No additional details available.</div>'
                '</div>',
                unsafe_allow_html=True
            )


# ============================================================
# RECOMMENDATIONS
# ============================================================

st.markdown(
    '<div class="section-title">🍿 Recommended For You</div>',
    unsafe_allow_html=True
)


recommendations = recommend(selected_index)


if recommendations:

    for index, movie in enumerate(recommendations, start=1):

        title = escape(str(movie["title"]))

        score = movie["score"]

        percentage = round(score * 100, 1)


        render_html(f"""
            <div class="recommendation-card">
                <span class="recommendation-number">#{index}</span>
                <span class="recommendation-title">{title}</span>
                <span style="float:right; color:#a5a5b0; font-size:13px;">
                    {percentage}% match
                </span>
            </div>
            """)


else:

    st.warning(
        "Sorry, I couldn't find recommendations for this movie."
    )


# ============================================================
# FOOTER
# ============================================================

render_html("""
<div class="footer">
    🎬 MovieVerse &nbsp;•&nbsp;
    Content-Based Movie Recommendation System
    <br><br>
    Built with Python • Pandas • Scikit-learn • Streamlit
</div>
""")