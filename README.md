# 🎬 StreamScope – Netflix Content Strategy Analyzer

### Insights into Global Streaming Trends

## About the Project

StreamScope is a data analytics and machine learning project that I developed to explore and understand Netflix's content library. The main idea behind this project is to discover how Netflix content has evolved over the years, which genres are most common, and how different countries contribute to its catalog.

Instead of simply analyzing the dataset using graphs, I wanted to build an interactive dashboard where users could explore the data, apply filters, and understand content trends more easily.

This project also helped me gain practical experience in Python, data analysis, machine learning, and dashboard development.

## Project Objectives

- Understand Netflix content distribution across different countries.
- Explore genre, rating, and release year trends.
- Analyze the growth of Movies and TV Shows over time.
- Group similar content using machine learning.
- Compare different classification algorithms.
- Build a user-friendly and interactive dashboard.

## About the Dataset

I used the Netflix Movies and TV Shows dataset available on Kaggle. The dataset contains information about content titles, genres, countries, ratings, release years, and duration.

| Category | Count |
|---|---:|
| Total Titles | 8,807 |
| Movies | 6,131 |
| TV Shows | 2,676 |
| Countries | 122 |
| Release Year Range | 1925–2021 |

Before performing the analysis, I cleaned the dataset by handling missing values, checking for duplicates, and standardizing the required columns.

## Technologies Used

- **Python** – Main programming language
- **Pandas and NumPy** – Data cleaning and processing
- **Matplotlib and Seaborn** – Exploratory data analysis
- **Plotly** – Interactive charts and visualizations
- **Scikit-learn** – Machine learning
- **Streamlit** – Dashboard development
- **Google Colab** – Project development and experimentation
- **GitHub** – Project hosting and version control

## Dashboard Features

The StreamScope dashboard consists of five main sections.

### 1. Overview

Provides a quick summary of the Netflix dataset, including the total number of titles, Movies, TV Shows, countries, content ratings, and content additions over time.

### 2. Content Analysis

Helps users explore the most common genres, year-wise genre trends, movie durations, TV show seasons, and content length categories.

### 3. Global Analysis

Displays an interactive world map and country-wise charts to understand how different countries contribute to the Netflix content library.

### 4. Machine Learning

Shows the results of K-Means clustering, classification models, model performance comparison, and important features used for classification.

### 5. Content Explorer

Allows users to search for specific Movies and TV Shows, apply different filters, explore content details, and download the filtered dataset as a CSV file.

## Machine Learning

As part of this project, I implemented both supervised and unsupervised machine learning techniques.

### K-Means Clustering

K-Means clustering was used to group content based on its characteristics. PCA visualization was included to help understand the distribution of the clusters.

### Classification

I trained and compared four machine learning algorithms to classify content into Movies and TV Shows.

| Model | Cross-Validation F1 Score |
|---|---:|
| Logistic Regression | 95.26% |
| Decision Tree | 94.54% |
| Random Forest | 95.32% |
| Support Vector Machine | 95.23% |

Among these models, Random Forest achieved the highest mean cross-validation F1 score.

### Random Forest Performance

| Metric | Score |
|---|---:|
| Accuracy | 95.57% |
| Precision | 94.16% |
| Recall | 95.66% |
| F1 Score | 94.86% |

The feature importance analysis showed that genres, content ratings, and release years contributed to the classification process.

## Key Findings

During the analysis, I observed that:

- Movies account for approximately 69.6% of the dataset, while TV Shows account for 30.4%.
- International Movies, Dramas, and Comedies are among the most common content categories.
- The United States is a major contributor to the Netflix content library.
- India also has a significant presence in the dataset.
- TV-MA and TV-14 are among the most frequently occurring content ratings.
- Random Forest achieved the highest mean cross-validation F1 score among the four evaluated classification models.

## Project Development Journey

I developed this project over eight weeks, completing each stage step by step.

| Week | Work |
|---|---|
| Week 1 | Dataset collection and understanding |
| Week 2 | Data cleaning and preprocessing |
| Week 3 | Exploratory data analysis |
| Week 4 | Feature engineering |
| Week 5 | K-Means clustering |
| Week 6 | Classification and model evaluation |
| Week 7 | Interactive dashboard development |
| Week 8 | Final testing and deployment |

## Project Structure

- `.streamlit/config.toml` – Dashboard theme configuration
- `app.py` – Main Streamlit application
- `netflix_clustered.csv` – Processed dataset with clustering results
- `feature_importance.csv` – Feature importance results
- `model_comparison.csv` – Classification model comparison
- `model_evaluation.csv` – Model evaluation metrics
- `requirements.txt` – Required Python libraries
- `README.md` – Project documentation

## How to Run the Project

1. Download or clone this repository.
2. Open a terminal inside the project folder.
3. Install the required libraries using:

   `pip install -r requirements.txt`

4. Run the Streamlit application using:

   `streamlit run app.py`

5. Open the local URL displayed in the terminal to explore the dashboard.

## Live Dashboard

Explore my interactive StreamScope dashboard online.

[Click here to launch StreamScope](https://streamscope-netflix-analyzer.streamlit.app/)


## What I Learned

Working on StreamScope helped me understand how a real-world data analytics project is developed from start to finish.

Through this project, I learned how to:

- Work with real-world datasets.
- Handle missing values and prepare data for analysis.
- Create meaningful visualizations.
- Perform feature engineering.
- Train and evaluate machine learning models.
- Compare different algorithms.
- Develop interactive dashboards using Streamlit.
- Identify and fix application errors.
- Prepare a project for online deployment.

This experience helped me improve both my technical and problem-solving skills.

## Limitations

The project is based on a historical Netflix dataset and does not represent the current Netflix catalog. Content availability does not necessarily reflect audience popularity or viewing preferences.

The dataset also does not reliably distinguish Netflix Originals from licensed content. Some genre labels may directly indicate whether a title is a Movie or TV Show, which should be considered when interpreting classification performance.

## Future Improvements

In the future, I would like to improve this project by:

- Using more recent Netflix datasets.
- Developing a personalized content recommendation system.
- Improving clustering results.
- Comparing Netflix with other streaming platforms.
- Adding more advanced analytics and visualizations.

## Conclusion

StreamScope was a valuable learning experience that allowed me to apply my knowledge of Python, data analytics, and machine learning to a practical project.

Building the interactive dashboard helped me understand how raw data can be transformed into meaningful insights that are easy to explore and understand.

I look forward to improving this project further as I continue learning new technologies.
