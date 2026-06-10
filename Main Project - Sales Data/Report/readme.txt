# Sales Data Analysis and Prediction

## Project Overview

This project focuses on cleaning, analyzing, visualizing, and predicting sales data using Python and Machine Learning. The dataset contains product sales information such as product name, quantity sold, price, and date of sale.

The project is divided into three major modules:

1. Data Cleaning
2. Data Visualization
3. Sales Prediction

---

## Project Structure

```text
Main Project - Sales Data
│
├── Code
│   ├── DataCleaning.py
│   ├── DataVisualization.py
│   └── SalesPrediction.py
│
├── Data
│   ├── salesdata.csv
│   └── cleaned_salesdata.csv
│
├── Output
│
├── Report
│
└── README.md
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

---

## Dataset Features

| Column Name  | Description          |
| ------------ | -------------------- |
| Product_Name | Name of the product  |
| Quantity     | Number of units sold |
| Price        | Product price        |
| Date         | Date of sale         |

---

## Data Cleaning

The DataCleaning.py module performs:

* Loading the dataset
* Handling missing values
* Converting date columns into datetime format
* Removing duplicate records
* Sorting data by date
* Saving the cleaned dataset

### Missing Value Handling

* Product_Name → Filled using Mode
* Quantity → Filled using Median
* Price → Filled using Median
* Date → Filled using Forward Fill

---

## Data Visualization

The DataVisualization.py module generates:

* Product-wise Sales Bar Chart
* Product Distribution Pie Chart
* Price Distribution Histogram
* Quantity Distribution Histogram
* Monthly Sales Trend Line Chart
* Correlation Heatmap
* Outlier Detection Boxplot
* Top Sales Analysis

These visualizations help understand sales trends and customer purchasing patterns.

---

## Machine Learning Model

The SalesPrediction.py module predicts product prices using historical sales data.

### Algorithm Used

Random Forest Regressor

### Features Used

* Product Name
* Quantity
* Year
* Month
* Day

### Target Variable

* Price

### Model Evaluation Metrics

* Mean Absolute Error (MAE)
* R² Score

---

## Installation

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

---

## How to Run

### Step 1: Data Cleaning

```bash
python DataCleaning.py
```

Generates:

```text
cleaned_salesdata.csv
```

### Step 2: Data Visualization

```bash
python DataVisualization.py
```

Displays analytical charts and graphs.

### Step 3: Sales Prediction

```bash
python SalesPrediction.py
```

Trains the model and predicts sales prices.

---

## Project Workflow

```text
Raw Dataset
     ↓
Data Cleaning
     ↓
Cleaned Dataset
     ↓
Data Visualization
     ↓
Feature Engineering
     ↓
Machine Learning Model
     ↓
Sales Prediction
```

---

## Future Enhancements

* Dashboard using Streamlit
* Interactive Data Visualizations
* Multiple Machine Learning Model Comparison
* Sales Forecasting
* Real-Time Sales Prediction System

---

## Author

Vishwa R

Second Year Student | Data Science & Machine Learning Enthusiast
