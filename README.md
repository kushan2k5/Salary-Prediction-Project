# Salary Prediction Using Linear Regression

Predicting salaries based on years of experience using regression analysis.

## Project Structure

```
Salary_Prediction_Project/
├── README.md
├── requirements.txt
├── data/               # Dataset directory
├── notebooks/          # Jupyter notebooks
├── src/                # Source code
└── outputs/            # Generated plots and results
```

## Setup

1. **Create virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate    # Windows
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download data** (if needed):
   ```bash
   python src/download_data.py
   ```

## Usage

- **Notebook**: Open `notebooks/Salary_Prediction_Regression.ipynb` in Jupyter or VS Code. Run from the project root directory. The notebook will auto-download the dataset if `data/Salary_Data.csv` is missing.
- **Script**: Run `python src/main.py` from the project root to execute the full pipeline. Plots are saved to `outputs/`.

## Dependencies

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
