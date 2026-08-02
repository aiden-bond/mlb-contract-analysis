# ⚾ MLB Contract Surplus Value Analysis

An end-to-end data science project evaluating MLB player contract efficiency by measuring on-field performance value against salary structures.

## 📌 Project Overview
Evaluating players based solely on WAR ignores contract context. This project calculates **Surplus Value** to identify high-yield bargains, overvalued contracts, and multi-year valuation curves:

$$\text{Surplus Value} = (\text{WAR} \times \text{Cost per WAR}) - \text{Annual Salary}$$

## 🛠️ Tech Stack & Tools
- **Language:** Python 3.10+
- **Data Collection:** `pybaseball` (FanGraphs & Baseball-Reference)
- **Data Manipulation:** `pandas`, `numpy`
- **Machine Learning:** `scikit-learn`
- **Environment:** VS Code, Virtual Environments (`.venv`)

## 🚀 How to Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/mlb-contract-analysis.git](https://github.com/YOUR-USERNAME/mlb-contract-analysis.git)
   cd mlb-contract-analysis