# Total Revenue per City

## Overview

The aim of the research is to perform an analysis on the sales dataset to understand how the sales revenue is distributed among different cities. The sales database contains records at transaction level such as orders, items, quantity, price, and city location.

---
##  Key Insight

This analysis depends on transactional data, such as order, product, pricing, and the location of 
customers, to explore the revenue by city. As observed, Amman makes revenue of “15,719 JOD”, almost
double than that earned from Irbid “7,251 JOD”. The other cities earn relatively less amount of
money. This is an important result for the analysis since the difference clearly implies 
a inconsistency in revenue generation. In particular, with such a high inconsistency, it calls for
more exploration as to why Amman is far better at generating revenues.

##  Project Structure

```
contributions/
└── AmerAlmajali/
    ├── generate_chart.py
    ├── full_data.csv
    ├── chart.png
    ├── requirements.txt
    └── README.md
```

---

##  Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd contributions/AmerAlmajali
```

### 2. Create virtual environment 

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows
# or
source .venv/bin/activate       # Mac/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

##  How to Run

Run the script to generate the chart:

```bash
python generate_chart.py
```

After running, the chart will be saved as:

```
chart.png
```

---

##  Data Description

The dataset (`full_data.csv`) includes:

- order id
- coustmer_id
- product_name
- product_id
- quantity
- unit_price
- order_date
- status
- category
- city
- revenue
- year_month 

---


##  Author

**Amer Almajali**
