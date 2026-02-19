# 💼 Salary Prediction Using Linear Regression

A Machine Learning project that predicts employee salaries based on their **Years of Experience** using **Simple Linear Regression**. This project demonstrates the complete ML workflow including data preprocessing, visualization, model training, evaluation, and prediction.

---

## 📌 Project Overview

Salary prediction is a common regression problem in Machine Learning. In this project, we build a Linear Regression model to understand the relationship between:

- 📈 Independent Variable: Years of Experience  
- 💰 Dependent Variable: Salary  

The model learns from historical data and predicts salary for new experience values.

---

## 🚀 Features

✔ Clean and structured ML project  
✔ Data visualization using Matplotlib & Seaborn  
✔ Linear Regression model using Scikit-Learn  
✔ Model evaluation with metrics  
✔ Automatic dataset download  
✔ Notebook and Script versions available  
✔ Saves plots and results automatically  

---

## 🧠 Machine Learning Workflow

This project follows the standard ML pipeline:

1. Data Collection  
2. Data Loading  
3. Data Visualization  
4. Train-Test Split  
5. Model Training  
6. Prediction  
7. Model Evaluation  
8. Result Visualization  

---

## 📁 Project Structure

```
Salary_Prediction_Project/
│
├── README.md
├── requirements.txt
│
├── data/
│   └── Salary_Data.csv
│
├── notebooks/
│   └── Salary_Prediction_Regression.ipynb
│
├── src/
│   ├── main.py
│   └── download_data.py
│
├── outputs/
│   ├── regression_plot.png
│   └── prediction_results.png
│
└── venv/
```

---

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```
git clone https://github.com/yourusername/Salary_Prediction_Project.git

cd Salary_Prediction_Project
```

---

### Step 2: Create Virtual Environment (Recommended)

Windows:

```
python -m venv venv

venv\Scripts\activate
```

Mac/Linux:

```
python3 -m venv venv

source venv/bin/activate
```

---

### Step 3: Install Dependencies

```
pip install -r requirements.txt
```

---

## 📊 Dataset

Dataset contains:

| Years of Experience | Salary |
|--------------------|--------|
| 1.1 | 39343 |
| 2.0 | 43525 |
| ... | ... |

Location:

```
data/Salary_Data.csv
```

If missing, run:

```
python src/download_data.py
```

---

## ▶ How to Run

### Option 1: Run Notebook

Open:

```
notebooks/Salary_Prediction_Regression.ipynb
```

Run all cells.

---

### Option 2: Run Python Script

```
python src/main.py
```

Outputs saved in:

```
outputs/
```

---

## 📈 Output

The project generates:

• Regression Line Plot  
• Prediction Visualization  
• Model Performance Results  

---

## 📉 Model Used

Algorithm: Linear Regression

Formula:

```
Salary = m × Experience + b
```

Where:

m = slope  
b = intercept  

---

## 📊 Model Evaluation Metrics

• Mean Squared Error (MSE)  
• R-Squared Score  

---

## 🛠 Technologies Used

| Technology | Purpose |
|----------|---------|
| Python | Programming |
| Pandas | Data Handling |
| NumPy | Numerical Computing |
| Matplotlib | Visualization |
| Seaborn | Visualization |
| Scikit-Learn | Machine Learning |

---

## 🎯 Learning Outcomes

You will learn:

• Linear Regression  
• ML Pipeline  
• Data Visualization  
• Model Training  
• Prediction  
• Evaluation  

---

## 💡 Future Improvements

• Add Multiple Linear Regression  
• Create Web App  
• Deploy Model  
• Add User Input Prediction  

---

## 👨‍💻 Author

Kushan Rana  

BCA Student  
Aspiring Data Scientist  

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub.

