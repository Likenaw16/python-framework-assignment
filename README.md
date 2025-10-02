# ****CORD-19 Data Explorer – Assignment Report
# Project Overview****

This project explores the COVID-19 Open Research Dataset (CORD-19) to analyze trends in scientific publications related to COVID-19. The goal was to practice data analysis, visualization, and building an interactive web application using Streamlit.

The assignment is divided into four parts:

Part 1:Data Loading & Exploration

Part 2:Data Cleaning & Preparation

Part 3:Data Analysis & Visualization

Part 4:Interactive Streamlit Application

**Dataset**

.File used in Notebook: metadata.csv
.File used for Streamlite app: metadata_clean.csv

.Source: [CORD-19 Kaggle Dataset](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge)

.Number of rows analyzed: 50,000 sample entries

.Columns used:

    .title – Paper title

    .authors – Author list

    .journal – Publishing journal

    .year – Publication year

    .abstract – Paper abstract

## Part 1: Data Exploration

.Dataset shape: 50,000 rows × 19 columns

.Checked column types, missing values, and general structure

.Sample output included:

    .Most columns are string/object type

    .Missing values in abstract (~14k), authors (~4.6k), and journal (~2.5k)

## Part 2: Data Cleaning

.Dropped irrelevant or empty columns (mag_id, arxiv_id, s2_id, who_covidence_id)

.Converted publish_time to datetime format

.Extracted year from publish_time for analysis

.Filled missing journal and authors where necessary or kept NaN

.Resulting cleaned dataset saved as metadata_clean.csv

## Part 3: Data Analysis & Visualization

1. Publications over time:

.Trend shows an increase in COVID-19 research papers starting from 2019–2021.

.Visualization: Line chart showing number of publications per year.

2. Top Journals:

.Bar chart of top 10 journals publishing COVID-19 research

.Example top journals: BMC Infectious Diseases, PLoS ONE, Nature Communications

3. Word Cloud of Titles:

.Most frequent words in paper titles visualized

.Common terms: COVID, SARS-CoV-2, infection, disease, patient

4. Author Analysis:

.The dataset allows filtering by authors and journals for focused analysis

.Example: Authors with the highest number of papers can be explored interactively

## Part 4: Streamlit Application

Features:

1.Year slider: Filter papers by publication year

2.Journal dropdown: Select a single journal or view all

3.Author search: Filter papers by author name (partial match)

4. Data preview: Shows a table of filtered papers (title, authors, journal, year)

5. Visualizations:

.Top 10 journals bar chart

.Word cloud of paper titles

.Publications over time line chart

Usage:

Ensure metadata_clean.csv and app.py are in the same folder

Run the app with:

python -m streamlit run app.py


The app opens in your default browser with interactive filters

## Findings & Insights

.COVID-19 publications spiked in 2020 and 2021

.Certain journals dominate the research output (top 10 journals publish ~40% of papers)

.Common research topics extracted from titles include viral infection, immunology, and patient treatment

.Author search and journal filters allow for targeted exploration of COVID-19 research trends
## Challenges & Learning

.Large dataset required sampling to work efficiently in Google Colab

.Handling missing values and inconsistent date formats

.Learning how to build a fully interactive Streamlit app with multiple filters

.Creating combined visualizations that dynamically respond to user input