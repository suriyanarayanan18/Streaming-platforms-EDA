Streaming Platform User Analysis

Netflix & Amazon Prime - User Behavior Insights

Overview

This project explores user behavior patterns across two major streaming platforms — Netflix and Amazon Prime — using publicly available user datasets. The goal was to understand how users differ by demographics, subscription type, device usage, and engagement, and to present these insights in a clean, reproducible analysis.

The project started as an exploratory notebook and was later restructured to run locally and reproducibly, following a clean project layout suitable for GitHub and portfolio sharing.

What This Project Covers

Data cleaning and preprocessing

Demographic analysis (age distribution, gender breakdown)

Subscription patterns (monthly vs annual)

Device usage trends

Comparison of user behavior across platforms

Exporting cleaned datasets and summary outputs

Project Structure
.
├── notebooks/        # Exploratory analysis and visualizations
├── src/              # Reproducible Python code (non-notebook)
├── data/             # Dataset folder (not included in repo)
├── outputs/          # Generated CSVs and results
├── requirements.txt  # Python dependencies
└── README.md

Data Source

The datasets used in this project were sourced from Kaggle and are not included in this repository due to licensing constraints.

To run the project locally, add the following files to a data/ folder in the project root:

Netflix_Userbase.csv

amazon_prime_users.csv

How to Run This Project Locally
1. Clone the repository
git clone https://github.com/yourusername/streaming-platform-user-analysis.git
cd streaming-platform-user-analysis

2. Install dependencies
pip install -r requirements.txt

3. Add the datasets

Create a data/ folder in the root directory and place the required CSV files inside it.

4. Run the analysis
python src/run.py


All cleaned datasets and summary outputs will be saved to the outputs/ folder.

Notes

The notebooks/ folder contains the original exploratory analysis and visualizations.

The src/run.py script allows the entire workflow to be reproduced without opening a notebook.

This structure was intentionally designed to separate exploration from execution, following common data engineering and analytics practices.

Tools & Libraries Used

Python

Pandas

NumPy

Matplotlib

Seaborn

Jupyter Notebook

Why This Project

This project was built to practice turning exploratory analysis into a clean, reproducible workflow, similar to how analytics projects are structured in real-world teams. It also reflects my interest in consumer analytics and data-driven storytelling within digital media platforms.
