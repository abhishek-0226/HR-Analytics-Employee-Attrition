# Power BI dashboard build guide

## Import
1. Open Power BI Desktop.
2. Select **Get data > Text/CSV** and import `data/hr_employee_attrition.csv`.
3. Rename the table to `Employees`.
4. Check data types: EmployeeNumber whole number; numeric HR fields whole number; text categories text.
5. Add the measures in `measures.dax`.

## Suggested one-page layout
- KPI cards: Total Employees, Attrition Count, Attrition Rate, Average Monthly Income.
- Clustered bar: Attrition Count by Department.
- 100% stacked bar: Attrition by OverTime.
- Column chart: Attrition Rate by Age band (create a calculated column or use Power Query).
- Bar chart: Attrition by JobRole.
- Matrix: Department > JobRole with headcount and attrition rate.
- Slicers: Department, Gender, JobRole, BusinessTravel, MaritalStatus.

## Design tips
Use a restrained two- or three-colour palette, consistent titles, clear percentage formatting,
and avoid displaying employee identifiers in the report. Add a note that this is synthetic data.
