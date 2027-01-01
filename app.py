
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Reel Insights",
    page_icon="🎬",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "reel_insights.db"


# --------------------------------------------------
# LOAD DATABASE
# --------------------------------------------------

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)

    movies = pd.read_sql_query("SELECT * FROM movies", conn)
    genres = pd.read_sql_query("SELECT * FROM genres", conn)
    movie_genres = pd.read_sql_query(
        "SELECT * FROM movie_genres", conn
    )
    cast = pd.read_sql_query('SELECT * FROM "cast"', conn)
    crew = pd.read_sql_query('SELECT * FROM "crew"', conn)
    keywords = pd.read_sql_query(
        "SELECT * FROM movie_keywords", conn
    )

    conn.close()

    movies["release_date"] = pd.to_datetime(
        movies["release_date"], errors="coerce"
    )

    return movies, genres, movie_genres, cast, crew, keywords


try:
    (
        movies,
        genres,
        movie_genres,
        cast,
        crew,
        keywords
    ) = load_data()

except Exception as e:
    st.error(f"Unable to load database: {e}")
    st.stop()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🎬 Reel Insights")
st.subheader(
    "An End-to-End Exploratory Data Analysis "
    "of the Global Movie Industry"
)

st.write(
    "Explore movie industry trends, financial performance, "
    "genres, actors, ratings and audience popularity "
    "using the TMDB dataset."
)

st.divider()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🎬 Reel Insights")

page = st.sidebar.radio(
    "Navigation",
    ["Filters", "Dashboard", "Query Explorer"]
)


# --------------------------------------------------
# FILTERS PAGE
# --------------------------------------------------

if page == "Filters":

    st.header("🔎 Movie Filters")

    filtered_movies = movies.copy()

    # Genre filter
    genre_options = sorted(genres["genre_name"].dropna().unique())

    selected_genres = st.multiselect(
        "Select Genre",
        genre_options,
        placeholder="Choose one or more genres"
    )

    if selected_genres:
        selected_genre_ids = genres[
            genres["genre_name"].isin(selected_genres)
        ]["genre_id"]

        selected_movie_ids = movie_genres[
            movie_genres["genre_id"].isin(selected_genre_ids)
        ]["movie_id"].unique()

        filtered_movies = filtered_movies[
            filtered_movies["movie_id"].isin(selected_movie_ids)
        ]

    # Rating filter
    min_rating = st.slider(
        "Minimum Movie Rating",
        min_value=0.0,
        max_value=10.0,
        value=0.0,
        step=0.5
    )

    filtered_movies = filtered_movies[
        filtered_movies["vote_average"] >= min_rating
    ]

    # Year filter
    valid_years = movies["release_date"].dropna().dt.year

    if not valid_years.empty:
        min_year = int(valid_years.min())
        max_year = int(valid_years.max())

        selected_years = st.slider(
            "Release Year Range",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year)
        )

        movie_years = filtered_movies["release_date"].dt.year

        filtered_movies = filtered_movies[
            movie_years.between(
                selected_years[0],
                selected_years[1]
            )
        ]

    # Language filter
    languages = sorted(
        movies["original_language"].dropna().unique()
    )

    selected_language = st.selectbox(
        "Original Language",
        ["All Languages"] + languages
    )

    if selected_language != "All Languages":
        filtered_movies = filtered_movies[
            filtered_movies["original_language"] == selected_language
        ]

    st.divider()

    st.metric(
        "Total Matching Movies",
        f"{len(filtered_movies):,}"
    )

    st.subheader("Filtered Movie Results")

    st.dataframe(
        filtered_movies[
            [
                "title",
                "release_date",
                "runtime",
                "original_language",
                "vote_average",
                "vote_count",
                "popularity"
            ]
        ].sort_values(
            "popularity",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

elif page == "Dashboard":

    st.header("📊 Movie Industry Dashboard")

    # KPI calculations
    total_movies = movies["movie_id"].nunique()
    total_genres = genres["genre_id"].nunique()
    total_actors = cast["person_id"].nunique()
    average_rating = movies["vote_average"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Movies", f"{total_movies:,}")
    col2.metric("Total Genres", f"{total_genres:,}")
    col3.metric("Total Actors", f"{total_actors:,}")
    col4.metric("Average Rating", f"{average_rating:.2f}/10")

    st.divider()

    # Top 10 highest-grossing movies
    st.subheader("🏆 Top 10 Highest-Grossing Movies")

    top_revenue = movies[
        movies["revenue"] > 0
    ].nlargest(10, "revenue")

    fig_revenue = px.bar(
        top_revenue.sort_values("revenue"),
        x="revenue",
        y="title",
        orientation="h",
        title="Top 10 Movies by Revenue",
        labels={
            "revenue": "Revenue ($)",
            "title": "Movie"
        }
    )

    st.plotly_chart(fig_revenue, use_container_width=True)

    st.divider()

    # Genre distribution
    st.subheader("🎭 Movie Distribution by Genre")

    genre_data = movie_genres.merge(
        genres,
        on="genre_id"
    )

    genre_counts = (
        genre_data.groupby("genre_name")["movie_id"]
        .nunique()
        .reset_index(name="movie_count")
        .sort_values("movie_count", ascending=False)
    )

    fig_genre = px.bar(
        genre_counts,
        x="genre_name",
        y="movie_count",
        title="Number of Movies in Each Genre",
        labels={
            "genre_name": "Genre",
            "movie_count": "Number of Movies"
        }
    )

    st.plotly_chart(fig_genre, use_container_width=True)

    st.divider()

    # Budget vs Revenue
    st.subheader("💰 Movie Budget vs Revenue")

    financial_data = movies[
        (movies["budget"] > 0) &
        (movies["revenue"] > 0)
    ]

    fig_scatter = px.scatter(
        financial_data,
        x="budget",
        y="revenue",
        hover_name="title",
        title="Budget vs Revenue",
        labels={
            "budget": "Budget ($)",
            "revenue": "Revenue ($)"
        },
        log_x=True,
        log_y=True
    )

    st.plotly_chart(fig_scatter, use_container_width=True)

    st.divider()

    # Key insights
    st.subheader("💡 Key Insights")

    highest_revenue_movie = movies.loc[
        movies["revenue"].idxmax()
    ]

    highest_rating_genre = genre_data.merge(
        movies[["movie_id", "vote_average"]],
        on="movie_id"
    ).groupby("genre_name")["vote_average"].mean().idxmax()

    highest_popularity_genre = genre_data.merge(
        movies[["movie_id", "popularity"]],
        on="movie_id"
    ).groupby("genre_name")["popularity"].mean().idxmax()

    st.write(
        f"• Highest revenue movie: "
        f"**{highest_revenue_movie['title']}**"
    )

    st.write(
        f"• Highest average-rated genre: "
        f"**{highest_rating_genre}**"
    )

    st.write(
        f"• Highest average-popularity genre: "
        f"**{highest_popularity_genre}**"
    )


# --------------------------------------------------
# SQL QUERY EXPLORER
# --------------------------------------------------

elif page == "Query Explorer":

    st.header("🗄️ SQL Query Explorer")

    st.write(
        "Explore the movie database using 10 predefined "
        "SQL analysis questions."
    )

    queries = {

        "Q1 - Action Movies Released After 2015": """
            SELECT DISTINCT
                m.title,
                m.release_date,
                m.vote_average,
                m.popularity
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            WHERE g.genre_name = 'Action'
              AND CAST(strftime('%Y', m.release_date) AS INTEGER) > 2015
            ORDER BY m.release_date DESC;
        """,

        "Q2 - Top 10 Highest-Grossing Movies with Genres": """
            SELECT
                m.title,
                m.revenue,
                GROUP_CONCAT(DISTINCT g.genre_name) AS genres
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            WHERE m.revenue > 0
            GROUP BY m.movie_id, m.title, m.revenue
            ORDER BY m.revenue DESC
            LIMIT 10;
        """,

        "Q3 - Average Budget and Revenue by Genre": """
            SELECT
                g.genre_name,
                COUNT(DISTINCT m.movie_id) AS total_movies,
                ROUND(AVG(NULLIF(m.budget, 0)), 2) AS avg_budget,
                ROUND(AVG(NULLIF(m.revenue, 0)), 2) AS avg_revenue
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            GROUP BY g.genre_name
            ORDER BY avg_revenue DESC;
        """,

        "Q4 - Top 10 Actors by Movie Count": """
            SELECT
                actor_name,
                COUNT(DISTINCT movie_id) AS movie_count
            FROM "cast"
            GROUP BY person_id, actor_name
            ORDER BY movie_count DESC
            LIMIT 10;
        """,

        "Q5 - Directors Who Have Directed More Than 3 Movies": """
            SELECT
                person_name AS director_name,
                COUNT(DISTINCT movie_id) AS total_movies
            FROM "crew"
            WHERE job = 'Director'
            GROUP BY person_id, person_name
            HAVING COUNT(DISTINCT movie_id) > 3
            ORDER BY total_movies DESC;
        """,

        "Q6 - Top 10 Most Frequently Used Keywords": """
            SELECT
                keyword_name,
                COUNT(DISTINCT movie_id) AS movie_count
            FROM movie_keywords
            GROUP BY keyword_id, keyword_name
            ORDER BY movie_count DESC
            LIMIT 10;
        """,

        "Q7 - Movies with Above-Average Budget and Below-Average Revenue": """
            SELECT
                title,
                budget,
                revenue,
                vote_average
            FROM movies
            WHERE budget > (
                SELECT AVG(budget) FROM movies
            )
            AND revenue < (
                SELECT AVG(revenue) FROM movies
            )
            ORDER BY budget DESC;
        """,

        "Q8 - Actors Who Appeared in Christopher Nolan Movies": """
            SELECT DISTINCT
                c.actor_name,
                m.title AS movie_title,
                m.release_date
            FROM "cast" c
            JOIN movies m
                ON c.movie_id = m.movie_id
            WHERE c.movie_id IN (
                SELECT movie_id
                FROM "crew"
                WHERE person_name = 'Christopher Nolan'
                  AND job = 'Director'
            )
            ORDER BY m.release_date, c.actor_name;
        """,

        "Q9 - Highest-Rated Genre (Minimum 20 Movies)": """
            SELECT
                g.genre_name,
                ROUND(AVG(m.vote_average), 2) AS avg_rating,
                COUNT(DISTINCT m.movie_id) AS total_movies
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            GROUP BY g.genre_name
            HAVING COUNT(DISTINCT m.movie_id) >= 20
            ORDER BY avg_rating DESC
            LIMIT 1;
        """,

        "Q10 - Top 10 Movies with the Most Keywords": """
            SELECT
                m.title,
                COUNT(mk.keyword_id) AS total_keywords
            FROM movies m
            JOIN movie_keywords mk
                ON m.movie_id = mk.movie_id
            GROUP BY m.movie_id, m.title
            ORDER BY total_keywords DESC
            LIMIT 10;
        """
    }

    descriptions = {
        "Q1 - Action Movies Released After 2015":
            "Finds all Action movies released after 2015.",

        "Q2 - Top 10 Highest-Grossing Movies with Genres":
            "Identifies the ten movies with the highest recorded revenue and their genres.",

        "Q3 - Average Budget and Revenue by Genre":
            "Compares average movie budgets and revenues across genres. Zero values are excluded from the averages.",

        "Q4 - Top 10 Actors by Movie Count":
            "Finds the ten actors with the most movie appearances.",

        "Q5 - Directors Who Have Directed More Than 3 Movies":
            "Identifies directors who have worked on more than three movies.",

        "Q6 - Top 10 Most Frequently Used Keywords":
            "Finds the keywords associated with the largest number of movies.",

        "Q7 - Movies with Above-Average Budget and Below-Average Revenue":
            "Finds movies whose budgets are above the overall average and revenues are below the overall average. This does not necessarily mean a financial loss.",

        "Q8 - Actors Who Appeared in Christopher Nolan Movies":
            "Lists actors appearing in movies directed by Christopher Nolan.",

        "Q9 - Highest-Rated Genre (Minimum 20 Movies)":
            "Finds the genre with the highest average rating among genres with at least 20 movies.",

        "Q10 - Top 10 Movies with the Most Keywords":
            "Finds the ten movies associated with the greatest number of keywords."
    }

    selected_query = st.selectbox(
        "Choose an SQL Analysis Question",
        list(queries.keys())
    )

    st.info(descriptions[selected_query])

    with st.expander("View SQL Query"):
        st.code(queries[selected_query], language="sql")

    if st.button("▶ Run SQL Query", type="primary"):

        try:
            conn = sqlite3.connect(DB_PATH)

            result = pd.read_sql_query(
                queries[selected_query],
                conn
            )

            conn.close()

            st.success(
                f"Query executed successfully! "
                f"{len(result):,} rows returned."
            )

            st.subheader("Query Results")

            st.dataframe(
                result,
                use_container_width=True,
                hide_index=True
            )

            # Download results
            csv_data = result.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇ Download Results as CSV",
                data=csv_data,
                file_name="reel_insights_query_results.csv",
                mime="text/csv"
            )

            # Simple charts for selected queries
            if selected_query.startswith("Q4") or selected_query.startswith("Q6") or selected_query.startswith("Q10"):

                if not result.empty:
                    label_column = result.columns[0]
                    value_column = result.columns[1]

                    fig = px.bar(
                        result.head(10).sort_values(value_column),
                        x=value_column,
                        y=label_column,
                        orientation="h",
                        title="Top Results"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

        except Exception as e:
            st.error(f"SQL query failed: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Reel Insights | TMDB Movie Industry Analysis | "
    "Built using Python, SQL, Pandas, Plotly and Streamlit"
)
