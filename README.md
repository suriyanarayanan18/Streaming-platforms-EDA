# Streaming Platforms User Analysis (Netflix vs Amazon Prime)

This repo contains a Jupyter notebook that compares user/device/subscription patterns between Netflix and Amazon Prime user-base datasets.

## Project structure

```
.
├─ notebooks/
│  └─ MINIPROJECT_SURIYA_local.ipynb
├─ data/                # put the input CSVs here (not committed by default)
├─ outputs/             # generated CSV summaries + cleaned datasets
├─ requirements.txt
└─ .gitignore
```

## Input data

Place these files in `./data`:

- `amazon_prime_users.csv`
- `Netflix Userbase.csv`

(These were sourced from Kaggle in the original project report.)

## Setup (local)

### Option A: venv
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
python -m ipykernel install --user --name miniproject-streaming --display-name "miniproject-streaming"
jupyter lab
```

Then open the notebook in `notebooks/` and run all cells.

### Option B: conda
```bash
conda create -n miniproject-streaming python=3.11 -y
conda activate miniproject-streaming
pip install -r requirements.txt
jupyter lab
```

## Outputs

The notebook writes results into `./outputs/`, including:

- `age_distribution_by_device.csv`
- `devicegender_summary.csv`
- `subscription_summary.csv`
- `subscription_summary_amazon.csv`
- `amazon_prime_users_cleaned.csv`
- `netflix_users_usa_cleaned.csv`
