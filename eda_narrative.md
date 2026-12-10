# Exploratory Data Analysis – Student Performance

The student performance dataset contains 120 records and 8 columns. It includes student identifiers, gender, course selection, study hours, attendance, previous scores, assignment completion, and final scores. This is a synthetic dataset created for practicing exploratory data analysis; it does not represent real students.

The descriptive statistics summarize the numerical columns through measures such as mean, standard deviation, minimum, and maximum. The average study time is 5.29 hours, while the average final score is 69.65. These values provide a starting point for understanding the sample.

The numeric distribution plots show how each numerical feature is spread and can help identify skewness or unusual values. The correlation heatmap indicates the strength and direction of linear relationships. The strongest absolute numeric correlation in this sample is between Study_Hours and Final_Score (r = 0.76); this association does not prove that one variable causes the other.

The category-count chart compares the frequencies of the available courses. The dataset has missing values in Attendance (5) and Course (3), so these should be investigated and handled before modelling. It is also important to check for duplicate rows, validate value ranges, and review possible outliers. Overall, this EDA provides an initial view of the data and identifies cleaning steps required before further analysis or predictive modelling.
