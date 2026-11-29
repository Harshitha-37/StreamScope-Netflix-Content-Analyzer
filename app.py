
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StreamScope",
    page_icon="🎬",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #141414;
}

h1, h2, h3 {
    color: #E50914;
}

[data-testid="stMetric"] {
    background-color: #242424;
    padding: 18px;
    border-radius: 10px;
    border: 1px solid #383838;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    data = pd.read_csv(
        BASE_DIR / "netflix_clustered.csv"
    )

    data["date_added"] = pd.to_datetime(
        data["date_added"],
        errors="coerce"
    )

    data["year_added"] = data["date_added"].dt.year

    for column in ["country", "listed_in", "rating"]:
        data[column] = data[column].fillna("Unknown")

    return data


df = load_data()

# ==========================================
# DASHBOARD TITLE
# ==========================================

st.title("🎬 StreamScope")

st.subheader(
    "Netflix Content Strategy Analyzer"
)

st.caption(
    "Insights into Global Streaming Trends"
)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("StreamScope")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Content Analysis",
        "Global Analysis",
        "Machine Learning",
        "Content Explorer"
    ]
)

st.sidebar.divider()

st.sidebar.header("Dashboard Filters")

# ==========================================
# CONTENT TYPE FILTER
# ==========================================

selected_types = st.sidebar.multiselect(
    "Select Content Type",
    options=sorted(df["type"].dropna().unique()),
    default=sorted(df["type"].dropna().unique())
)

# ==========================================
# RELEASE YEAR FILTER
# ==========================================

min_year = int(df["release_year"].min())
max_year = int(df["release_year"].max())

year_range = st.sidebar.slider(
    "Release Year Range",
    min_year,
    max_year,
    (min_year, max_year)
)

# ==========================================
# COUNTRY FILTER
# ==========================================

countries = sorted({
    country.strip()
    for value in df["country"]
    for country in value.split(",")
    if country.strip()
    and country.strip() != "Unknown"
})

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    options=countries
)

# ==========================================
# GENRE FILTER
# ==========================================

genres = sorted({
    genre.strip()
    for value in df["listed_in"]
    for genre in value.split(",")
    if genre.strip()
    and genre.strip() != "Unknown"
})

selected_genres = st.sidebar.multiselect(
    "Select Genres",
    options=genres
)

# ==========================================
# RATING FILTER
# ==========================================

selected_ratings = st.sidebar.multiselect(
    "Select Ratings",
    options=sorted(df["rating"].unique())
)

# ==========================================

# APPLY FILTERS
# ==========================================

mask = (
    df["type"].isin(selected_types)
    &
    df["release_year"].between(
        year_range[0],
        year_range[1]
    )
)

if selected_countries:

    mask &= df["country"].apply(
        lambda value: any(
            country.strip() in selected_countries
            for country in str(value).split(",")
        )
    )

if selected_genres:

    mask &= df["listed_in"].apply(
        lambda value: any(
            genre.strip() in selected_genres
            for genre in str(value).split(",")
        )
    )

if selected_ratings:

    mask &= df["rating"].isin(selected_ratings)

filtered_df = df.loc[mask].copy()

st.sidebar.metric(
    "Matching Titles",
    len(filtered_df)
)

# ==========================================
# CHART FUNCTION
# ==========================================

def show_chart(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#141414",
        plot_bgcolor="#141414"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


if filtered_df.empty and page != "Machine Learning":

    st.warning(
        "No titles match your selected filters."
    )

    st.stop()

# ==========================================
# PAGE 1 - OVERVIEW
# ==========================================

if page == "Overview":

    st.header("Netflix Content Overview")

    total_titles = len(filtered_df)

    movies = (
        filtered_df["type"] == "Movie"
    ).sum()

    tv_shows = (
        filtered_df["type"] == "TV Show"
    ).sum()

    total_countries = len({
        country.strip()
        for value in filtered_df["country"]
        for country in value.split(",")
        if country.strip()
        and country.strip() != "Unknown"
    })

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Titles", f"{total_titles:,}")

    col2.metric("Movies", f"{movies:,}")

    col3.metric("TV Shows", f"{tv_shows:,}")

    col4.metric("Countries", total_countries)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        content_counts = (
            filtered_df["type"]
            .value_counts()
            .rename_axis("Type")
            .reset_index(name="Count")
        )

        fig = px.pie(
            content_counts,
            names="Type",
            values="Count",
            hole=0.5,
            title="Movies vs TV Shows",
            color_discrete_sequence=[
                "#E50914", "#777777"
            ]
        )

        show_chart(fig)

    with col2:

        ratings = (
            filtered_df["rating"]
            .value_counts()
            .rename_axis("Rating")
            .reset_index(name="Count")
            .head(10)
        )

        fig = px.bar(
            ratings,
            x="Rating",
            y="Count",
            title="Top Content Ratings",
            color_discrete_sequence=["#E50914"]
        )

        show_chart(fig)

    yearly_data = (
        filtered_df
        .dropna(subset=["year_added"])
        .groupby(["year_added", "type"])
        .size()
        .reset_index(name="Count")
    )

    fig = px.line(
        yearly_data,
        x="year_added",
        y="Count",
        color="type",
        markers=True,
        title="Netflix Content Additions Over Time",
        labels={
            "year_added": "Year Added",
            "type": "Content Type"
        }
    )

    show_chart(fig)

    st.info(
        "This dashboard represents a historical "
        "Netflix catalog snapshot, not live "
        "streaming availability."
    )

# ==========================================
# PAGE 2 - CONTENT ANALYSIS
# ==========================================

elif page == "Content Analysis":

    st.header("Content and Genre Analysis")

    genre_data = (
        filtered_df["listed_in"]
        .str.split(",")
        .explode()
        .str.strip()
    )

    genre_data = genre_data[
        ~genre_data.isin(["", "Unknown"])
    ]

    genre_counts = (
        genre_data.value_counts()
        .head(10)
        .rename_axis("Genre")
        .reset_index(name="Count")
    )

    fig = px.bar(
        genre_counts,
        x="Count",
        y="Genre",
        orientation="h",
        title="Top 10 Netflix Genres",
        color_discrete_sequence=["#E50914"]
    )

    fig.update_yaxes(
        categoryorder="total ascending"
    )

    show_chart(fig)

    # Top genres by year added

    available_years = sorted(
        filtered_df["year_added"]
        .dropna()
        .astype(int)
        .unique(),
        reverse=True
    )

    if available_years:

        selected_year = st.selectbox(
            "Select Year Added for Genre Analysis",
            available_years
        )

        year_genres = (
            filtered_df[
                filtered_df["year_added"]
                == selected_year
            ]["listed_in"]
            .str.split(",")
            .explode()
            .str.strip()
        )

        year_genres = year_genres[
            ~year_genres.isin(["", "Unknown"])
        ]

        year_genres = (
            year_genres.value_counts()
            .head(10)
            .rename_axis("Genre")
            .reset_index(name="Count")
        )

        fig = px.bar(
            year_genres,
            x="Genre",
            y="Count",
            title=f"Top Genres Added in {selected_year}",
            color_discrete_sequence=["#E50914"]
        )

        show_chart(fig)

    col1, col2 = st.columns(2)

    with col1:

        movie_data = filtered_df[
            (filtered_df["type"] == "Movie")
            &
            (filtered_df["duration_unit"] == "Minutes")
        ]

        fig = px.histogram(
            movie_data,
            x="duration_value",
            nbins=30,
            title="Movie Duration Distribution",
            labels={
                "duration_value": "Minutes"
            },
            color_discrete_sequence=["#E50914"]
        )

        show_chart(fig)

    with col2:

        tv_data = filtered_df[
            (filtered_df["type"] == "TV Show")
            &
            (filtered_df["duration_unit"] == "Seasons")
        ]

        fig = px.histogram(
            tv_data,
            x="duration_value",
            title="TV Show Seasons Distribution",
            labels={
                "duration_value": "Seasons"
            },
            color_discrete_sequence=["#888888"]
        )

        show_chart(fig)

    length_counts = (
        filtered_df["content_length_category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Count")
    )

    fig = px.bar(
        length_counts,
        x="Category",
        y="Count",
        title="Content Length Categories",
        color="Category"
    )

    show_chart(fig)

# ==========================================
# PAGE 3 - GLOBAL ANALYSIS
# ==========================================

elif page == "Global Analysis":

    st.header("Global Netflix Content Analysis")

    country_data = filtered_df.copy()

    country_data["country"] = (
        country_data["country"].str.split(",")
    )

    country_data = country_data.explode("country")

    country_data["country"] = (
        country_data["country"].str.strip()
    )

    country_data = country_data[
        ~country_data["country"].isin(
            ["Unknown", ""]
        )
    ]

    country_data = country_data.drop_duplicates(
        subset=["show_id", "country"]
    )

    if selected_countries:

        country_data = country_data[
            country_data["country"].isin(
                selected_countries
            )
        ]

    country_counts = (
        country_data["country"]
        .value_counts()
        .rename_axis("Country")
        .reset_index(name="Count")
    )

    if country_counts.empty:

        st.info("No known country information.")

    else:

        fig = px.choropleth(
            country_counts,
            locations="Country",
            locationmode="country names",
            color="Count",
            hover_name="Country",
            color_continuous_scale="Reds",
            title="Global Content Contributions"
        )

        show_chart(fig)

        fig = px.bar(
            country_counts.head(10),
            x="Count",
            y="Country",
            orientation="h",
            title="Top 10 Contributing Countries",
            color_discrete_sequence=["#E50914"]
        )

        fig.update_yaxes(
            categoryorder="total ascending"
        )

        show_chart(fig)

        top_countries = (
            country_counts.head(10)["Country"]
        )

        country_type = (
            country_data[
                country_data["country"].isin(
                    top_countries
                )
            ]
            .groupby(["country", "type"])
            .size()
            .reset_index(name="Count")
        )

        fig = px.bar(
            country_type,
            x="country",
            y="Count",
            color="type",
            barmode="group",
            title="Movies vs TV Shows by Country"
        )

        show_chart(fig)

    st.caption(
        "Countries represent content-associated "
        "countries, not regional viewing availability."
    )

# ==========================================
# PAGE 4 - MACHINE LEARNING
# ==========================================

elif page == "Machine Learning":

    st.header("Machine Learning Insights")

    st.caption(
        "Saved model evaluation results represent "
        "the original training and testing experiment. "
        "Sidebar filters do not change those scores."
    )

    tab1, tab2 = st.tabs([
        "K-Means Clustering",
        "Classification Results"
    ])

    # CLUSTERING RESULTS

    with tab1:

        st.subheader("Content Clustering")

        if filtered_df.empty:

            st.info("No titles match the filters.")

        else:

            cluster_counts = (
                filtered_df["cluster"]
                .value_counts()
                .sort_index()
                .rename_axis("Cluster")
                .reset_index(name="Count")
            )

            cluster_counts["Cluster"] = (
                cluster_counts["Cluster"].astype(str)
            )

            st.metric(
                "Clusters in Filtered Data",
                filtered_df["cluster"].nunique()
            )

            fig = px.bar(
                cluster_counts,
                x="Cluster",
                y="Count",
                color="Cluster",
                title="Content Cluster Distribution"
            )

            show_chart(fig)

            cluster_plot = filtered_df.copy()

            cluster_plot["cluster"] = (
                cluster_plot["cluster"].astype(str)
            )

            fig = px.scatter(
                cluster_plot,
                x="PCA1",
                y="PCA2",
                color="cluster",
                hover_name="title",
                hover_data=["type", "rating"],
                title="K-Means Clusters Using PCA"
            )

            show_chart(fig)

            st.subheader("Cluster Content Details")

            selected_cluster = st.selectbox(
                "Select Cluster",
                sorted(
                    filtered_df["cluster"].unique()
                )
            )

            cluster_titles = filtered_df[
                filtered_df["cluster"]
                == selected_cluster
            ]

            st.dataframe(
                cluster_titles[[
                    "title",
                    "type",
                    "listed_in",
                    "rating"
                ]],
                use_container_width=True,
                hide_index=True
            )

    # CLASSIFICATION RESULTS

    with tab2:

        st.subheader("Classification Model Performance")

        evaluation = pd.read_csv(
            BASE_DIR / "model_evaluation.csv"
        )

        result = evaluation.iloc[0]

        st.success(
            f"Best Model: {result['Model']}"
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Accuracy",
            f"{result['Accuracy'] * 100:.2f}%"
        )

        col2.metric(
            "Precision",
            f"{result['Precision'] * 100:.2f}%"
        )

        col3.metric(
            "Recall",
            f"{result['Recall'] * 100:.2f}%"
        )

        col4.metric(
            "F1 Score",
            f"{result['F1 Score'] * 100:.2f}%"
        )

        comparison = pd.read_csv(
            BASE_DIR / "model_comparison.csv"
        )

        fig = px.bar(
            comparison,
            x="Model",
            y="CV F1 Score",
            color="Model",
            title="Classification Model Comparison"
        )

        fig.update_yaxes(range=[0, 1])

        show_chart(fig)

        importance = pd.read_csv(
            BASE_DIR / "feature_importance.csv"
        )

        importance = importance.sort_values(
            "Importance",
            ascending=False
        ).head(10)

        fig = px.bar(
            importance,
            x="Importance",
            y="Feature",
            orientation="h",
            title="Top 10 Important Features",
            color_discrete_sequence=["#E50914"]
        )

        fig.update_yaxes(
            categoryorder="total ascending"
        )

        show_chart(fig)

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

# ==========================================
# PAGE 5 - CONTENT EXPLORER
# ==========================================

elif page == "Content Explorer":

    st.header("Netflix Content Explorer")

    search = st.text_input(
        "Search for a Movie or TV Show"
    )

    search_data = filtered_df.copy()

    if search:

        search_data = search_data[
            search_data["title"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

    st.metric(
        "Search Results",
        len(search_data)
    )

    display_columns = [
        "title",
        "type",
        "country",
        "release_year",
        "rating",
        "duration",
        "listed_in",
        "description"
    ]

    st.dataframe(
        search_data[display_columns],
        use_container_width=True,
        hide_index=True
    )

    csv_data = search_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Filtered Dataset",
        data=csv_data,
        file_name="streamscope_results.csv",
        mime="text/csv"
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "StreamScope | Netflix Content Strategy Analyzer "
    "| Infosys Internship Project"
)
