-- 1. Overall headcount and attrition
SELECT COUNT(*) AS employees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS leavers,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees;

-- 2. Attrition rate by department
SELECT Department, COUNT(*) AS headcount,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS leavers,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees GROUP BY Department ORDER BY attrition_rate_pct DESC;

-- 3. Attrition by overtime
SELECT OverTime, COUNT(*) AS headcount,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees GROUP BY OverTime ORDER BY attrition_rate_pct DESC;

-- 4. Attrition by job satisfaction
SELECT JobSatisfaction, COUNT(*) AS headcount,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees GROUP BY JobSatisfaction ORDER BY JobSatisfaction;

-- 5. Age bands
SELECT CASE WHEN Age < 25 THEN 'Under 25'
            WHEN Age < 35 THEN '25-34'
            WHEN Age < 45 THEN '35-44'
            WHEN Age < 55 THEN '45-54' ELSE '55+' END AS age_band,
       COUNT(*) AS headcount,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees GROUP BY age_band ORDER BY age_band;

-- 6. Average monthly income: leavers vs stayers
SELECT Attrition, ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees GROUP BY Attrition;

-- 7. Employees with multiple risk signals (descriptive screening, not a diagnosis)
SELECT EmployeeNumber, Department, JobRole, OverTime, JobSatisfaction,
       WorkLifeBalance, YearsAtCompany
FROM employees
WHERE OverTime='Yes' AND (JobSatisfaction <= 2 OR WorkLifeBalance <= 2)
ORDER BY YearsAtCompany;
