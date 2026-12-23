-- SQLite-compatible table definition. Import data/hr_employee_attrition.csv
-- using DB Browser for SQLite / SQLiteStudio, naming the table employees.
CREATE TABLE IF NOT EXISTS employees (
    EmployeeNumber INTEGER PRIMARY KEY,
    Age INTEGER, Attrition TEXT, BusinessTravel TEXT, DailyRate INTEGER,
    Department TEXT, DistanceFromHome INTEGER, Education INTEGER,
    EducationField TEXT, EnvironmentSatisfaction INTEGER, Gender TEXT,
    HourlyRate INTEGER, JobInvolvement INTEGER, JobLevel INTEGER,
    JobRole TEXT, JobSatisfaction INTEGER, MaritalStatus TEXT,
    MonthlyIncome INTEGER, MonthlyRate INTEGER, NumCompaniesWorked INTEGER,
    OverTime TEXT, PercentSalaryHike INTEGER, PerformanceRating INTEGER,
    RelationshipSatisfaction INTEGER, StockOptionLevel INTEGER,
    TotalWorkingYears INTEGER, TrainingTimesLastYear INTEGER,
    WorkLifeBalance INTEGER, YearsAtCompany INTEGER,
    YearsInCurrentRole INTEGER, YearsSinceLastPromotion INTEGER,
    YearsWithCurrManager INTEGER
);
