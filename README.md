# HR Analytics – Employee Attrition Analysis & Prediction

A portfolio project that explores employee attrition patterns with **Python, SQL and Power BI**, then compares baseline machine-learning classifiers.

> **Important data note:** The included 1,470-row dataset is synthetically generated for learning and demonstration. It is not the original IBM HR Analytics dataset, not real employee data, and not evidence of real-world predictive performance. State this clearly if you publish the project.

## Business problem
Employee turnover can increase recruitment costs, disrupt teams and reduce productivity. This project explores which workforce characteristics are associated with attrition and demonstrates how HR teams could monitor patterns responsibly.

## Project objectives
- Measure overall attrition and compare rates across departments and job roles.
- Explore overtime, satisfaction, work-life balance, tenure and travel patterns.
- Answer business questions using SQL.
- Build an interactive Power BI dashboard.
- Train and compare Logistic Regression and Random Forest classifiers.
- Explain model limitations and responsible-use considerations.

## Repository structure
```text
hr-analytics-employee-attrition/
├── data/
│   ├── hr_employee_attrition.csv
│   └── DATA_DICTIONARY.md
├── src/
│   └── analyze_and_model.py
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
├── powerbi/
│   ├── measures.dax
│   └── dashboard_guide.md
├── reports/
│   ├── attrition_distribution.png
│   ├── attrition_by_overtime.png
│   └── attrition_by_department.png
├── requirements.txt
└── README.md
```

## Tools
- Python: pandas, NumPy, scikit-learn, Matplotlib
- SQL: SQLite-compatible queries
- Power BI: DAX measures and dashboard design guide

## Run the Python analysis
Use Python 3.10 or newer.

```bash
# 1. Clone the repository
git clone <your-github-repository-url>
cd hr-analytics-employee-attrition

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run analysis and model comparison
python src/analyze_and_model.py
```

The script writes `reports/model_metrics.csv`, `reports/model_metrics.json` and `reports/confusion_matrix.png`.

## SQL analysis
Import `data/hr_employee_attrition.csv` into SQLite and name the table `employees`. Run:
- `sql/schema.sql` if creating the table manually, or use your SQLite import wizard.
- `sql/analysis_queries.sql` for the business questions.

## Power BI dashboard
Follow `powerbi/dashboard_guide.md` and add measures from `powerbi/measures.dax`. Save your finished dashboard as `HR_Attrition_Dashboard.pbix` in the `powerbi/` folder before publishing your completed portfolio.

## Questions explored
1. What percentage of employees are labelled as attrition cases?
2. Which departments and roles have the highest attrition rate?
3. How does overtime relate to attrition?
4. Does job satisfaction vary between leavers and stayers?
5. How do tenure and work-life balance relate to attrition?
6. How do model precision, recall, F1-score and ROC-AUC compare?

## Model approach
- 80/20 stratified train-test split.
- Median imputation and standard scaling for numeric features.
- Most-frequent imputation and one-hot encoding for categorical features.
- Logistic Regression and Random Forest with class weighting.
- Evaluation using accuracy, precision, recall, F1-score and ROC-AUC.

Because attrition is the minority class, **accuracy alone is not enough**. Review recall and precision together. A false positive can unfairly label an employee as a flight risk; a false negative can miss a retention concern.

## Responsible use and limitations
- This is a synthetic teaching dataset. Patterns are intentionally simulated and may reflect the way the data was generated.
- The model is for learning only. Do not use it to rank, monitor, discipline, hire, promote or terminate real employees.
- Protected or sensitive attributes can create unfair outcomes. A real HR deployment would require legal review, employee consultation, bias testing, strong privacy controls and human oversight.
- A model association does not prove causation. For example, overtime may correlate with attrition without being the sole cause.




