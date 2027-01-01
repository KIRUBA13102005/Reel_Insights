
# 🎬 Reel Insights
## An End-to-End Exploratory Data Analysis of the Global Movie Industry (TMDB)

### 📌 Project Overview

Reel Insights is a data analytics project that explores the global movie industry using the TMDB movie dataset.

The project uses SQL, Python, Pandas and interactive visualizations to analyze movie performance, genres, actors, directors, budgets, revenues, ratings and audience popularity.

An interactive Streamlit web application allows users to explore movie data through filters, dashboards and SQL queries.

### 🎯 Project Objectives

- Analyze movie industry trends and patterns.
- Explore movie budgets, revenues and profitability.
- Identify popular genres, actors and directors.
- Analyze movie ratings and audience popularity.
- Perform SQL-based data analysis.
- Build interactive visualizations.
- Develop a user-friendly Streamlit dashboard.

### 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| SQLite | Database management |
| SQL | Database queries |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Web application |
| Jupyter Notebook | Data analysis |

### 📂 Dataset Description

The project uses six CSV files:

| Dataset | Description |
|---|---|
| movies.csv | Movie details, budget, revenue and ratings |
| genres.csv | Movie genre information |
| movie_genres.csv | Movie and genre relationships |
| cast.csv | Actors and character information |
| crew.csv | Directors and crew information |
| movie_keywords.csv | Keywords associated with movies |

### 🧹 Data Cleaning

The following preprocessing operations were performed:

- Inspected dataset shapes and data types.
- Identified and removed duplicate records.
- Converted release dates into datetime format.
- Checked missing values.
- Identified orphan records.
- Checked invalid genre references.
- Treated zero budget and revenue values as unknown for financial analysis.
- Created cleaned CSV files.
- Stored cleaned datasets in an SQLite database.

### 📊 Data Analysis

Four Jupyter notebooks were developed:

1. `01_data_cleaning.ipynb` – Data cleaning and preprocessing.
2. `02_sql_analysis.ipynb` – SQL-based analysis with 10 questions.
3. `03_pandas_analysis.ipynb` – Pandas analysis with 10 questions.
4. `04_visualizations.ipynb` – Data visualization with 12 charts.

### 🔍 Key Findings

- The cleaned database contains **2,503 movies** across **19 genres**.
- The database contains **11,300 unique cast members**.
- Action movies released after 2015: **268**.
- War is the highest-rated genre among genres with at least 20 movies, with an average rating of approximately **7.36**.
- Adventure has the highest average recorded revenue among genres.
- Samuel L. Jackson has the highest number of movie appearances among the analyzed actors, with **39 movies**.
- 2016 has the highest number of movie releases in the dataset, with **121 movies**.
- Runtime analysis identified 60 statistical outliers.

### 🌐 Streamlit Web Application

The interactive application contains three main sections:

#### 1. Filters
- Filter movies by genre.
- Filter by minimum rating.
- Filter by release year.
- Filter by original language.
- View matching movie records.

#### 2. Dashboard
- Total movies.
- Total genres.
- Total actors.
- Average movie rating.
- Top 10 highest-grossing movies.
- Genre distribution.
- Budget versus revenue analysis.
- Key industry insights.

#### 3. SQL Query Explorer
- Execute 10 predefined SQL queries.
- View query results in tables.
- View charts for selected queries.
- Download query results as CSV files.

### 🚀 How to Run the Project

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd Reel_Insights
```

**Step 3: Create a virtual environment**

```bash
python3 -m venv .venv
```

**Step 4: Activate the environment**

Mac/Linux:

```bash
source .venv/bin/activate
```

**Step 5: Install dependencies**

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit jupyter sqlalchemy
```

**Step 6: Run the application**

```bash
python -m streamlit run app.py
```

The application will open in your browser.

### 📁 Project Structure

```text
Reel_Insights/
│
├── data/
│   ├── movies.csv
│   ├── genres.csv
│   ├── movie_genres.csv
│   ├── cast.csv
│   ├── crew.csv
│   └── movie_keywords.csv
│
├── cleaned_data/
│
├── 01_data_cleaning.ipynb
├── 02_sql_analysis.ipynb
├── 03_pandas_analysis.ipynb
├── 04_visualizations.ipynb
│
├── reel_insights.db
├── app.py
└── README.md
```

### 👨‍💻 Project Information

**Project Name:** Reel Insights

**Domain:** Data Analytics

**Dataset:** TMDB Movie Dataset

**Project Type:** Final Year Academic Project

**Developed Using:** Python, SQL, Pandas and Streamlit

---

*Reel Insights – Exploring the Global Movie Industry Through Data.*

## 📸 Application Screenshots

### 1. Dashboard
![Reel Insights Dashboard](screenshots/dashboard.png)

### 2. Movie Filters
![Movie Filters](screenshots/filters.png)

### 3. SQL Query Explorer
![SQL Query Explorer](screenshots/query_explorer.png)
