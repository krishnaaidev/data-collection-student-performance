# Data Source Report: Student Performance Analytics Project

## 1. Introduction

This report documents the data source identification and collection process for an educational analytics project focused on student performance prediction. The primary goal is to locate, evaluate, and document reliable datasets that contain student demographic, behavioral, and academic performance metrics. This project serves as a practical exercise in data collection methodology, demonstrating the application of web scraping, SQL queries, and API integration while reinforcing the distinction between primary and secondary data sources.

## 2. Data Source Identification

Based on a comprehensive search of public data repositories, the following datasets have been identified as suitable for student performance analysis:

### Primary Dataset: UCI Machine Learning Repository — Student Performance
- **Source:** UCI Machine Learning Repository
- **Dataset ID:** 320
- **URL:** [https://archive.ics.uci.edu/dataset/320/student+performance](https://archive.ics.uci.edu/dataset/320/student+performance)
- **Original Creators:** Paulo Cortez and Alice Silva (2008)
- **Description:** This dataset contains student achievement records from two Portuguese secondary schools, including demographic information, social and school-related features, and academic grades. It is widely used in educational data mining research and provides a rich set of attributes for predicting student outcomes.
- **Data Attributes:** Student grades (G1, G2, G3), demographic information, family background, study habits, and lifestyle choices.
- **Format:** CSV files (`student-mat.csv` and `student-por.csv`)

### Secondary Dataset: Kaggle — Student Performance and Learning Behavior Dataset
- **Source:** Kaggle (via Zenodo repository)
- **DOI:** [10.5281/zenodo.16459132](https://zenodo.org/records/16459132)
- **Description:** This dataset integrates quantitative data on student learning behaviors, engagement patterns, demographics, and academic performance. It was compiled by merging two publicly available Kaggle datasets, resulting in a combined file containing 14,003 student records with 16 attributes.
- **Data Attributes:** StudyHours, Attendance, Extracurricular, AssignmentCompletion, OnlineCourses, Discussions, Resources, Internet, EduTech, Motivation, StressLevel, Gender, Age, LearningStyle, ExamScore, FinalGrade.
- **Format:** CSV (`merged_dataset.csv`)

### Tertiary Dataset: Mendeley Data — Student Performance Prediction Dataset
- **Source:** Mendeley Data
- **DOI:** 10.17632/98hdyhxf58.1
- **Description:** A preprocessed version of the original Cortez and Silva (2008) dataset, prepared for machine learning applications. It includes data cleaning, label preparation, feature selection, and grade transformation.
- **Format:** ZIP archive containing CSV

## 3. Primary vs. Secondary Data

Understanding the distinction between primary and secondary data is essential for proper research design:

| Aspect | Primary Data | Secondary Data |
|--------|--------------|----------------|
| **Definition** | Original data collected firsthand by the researcher for a specific purpose | Data collected by someone else for a different purpose and reused |
| **Collection Method** | Surveys, interviews, observations, experiments, direct measurements | Existing databases, published reports, public datasets, literature reviews |
| **Timeliness** | Real-time or recent data tailored to current research questions | Historical or past data that may require validation for current use |
| **Control** | Full control over data quality, variables, and collection methods | Limited control; must rely on original collectors' methodologies |
| **Cost & Time** | Higher cost and longer collection time | Lower cost and faster access |

**For this project:** All identified datasets constitute **secondary data sources** because they were originally collected by other researchers (Cortez & Silva, Kaggle contributors) and are being reused for our analysis. This aligns with the project's objective of practicing data collection from public repositories rather than conducting primary research.

## 4. Data Collection Tools and Methods

### 4.1 Web Scraping with Python (BeautifulSoup)
- **Purpose:** Extract data from websites when APIs are unavailable.
- **Key Libraries:** `requests`, `BeautifulSoup`, `pandas`.

### 4.2 SQL for Database Queries
- **Purpose:** Extract data from relational databases using structured queries.
- **Core Operations:** `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, aggregate functions.

### 4.3 REST API Integration (Python Requests)
- **Purpose:** Programmatically access data from web services and data platforms.
- **Key Library:** `requests`.

## 5. Data Source Evaluation

| Criterion | UCI Dataset | Kaggle/Zenodo Dataset | Mendeley Dataset |
|-----------|-------------|----------------------|------------------|
| **Reliability** | High — peer-reviewed source | Medium — compiled from public Kaggle sources | High — preserved version with DOI |
| **Relevance** | Excellent — specifically designed for student performance prediction | Good — includes learning behaviors and engagement metrics | Excellent — research-ready for ML applications |
| **Completeness** | Complete — all attributes documented | Complete — 14,003 records with 16 attributes | Complete — preprocessed and clean |
| **Accessibility** | Free public access | Free public access | Free public access |
| **Documentation** | Comprehensive data dictionary | Basic variable descriptions | Detailed methodology provided |

**Recommended Data Source:** The **UCI Machine Learning Repository Student Performance dataset** is recommended as the primary source due to its established reputation, comprehensive documentation, and proven utility in peer-reviewed research.

## 6. Sample Raw Data

A sample of the UCI Student Performance dataset (`student-mat.csv`) is included in the `data/raw/` directory. The file contains 395 records with 33 attributes. Key variables include:

- `school`: Student's school (GP = Gabriel Pereira, MS = Mousinho da Silveira)
- `sex`: Student's sex (F = female, M = male)
- `age`: Student's age (numeric: 15–22)
- `address`: Student's home address type (U = urban, R = rural)
- `Medu`: Mother's education (0–4 scale)
- `Fedu`: Father's education (0–4 scale)
- `studytime`: Weekly study time (1: <2 hours, 2: 2–5 hours, 3: 5–10 hours, 4: >10 hours)
- `failures`: Number of past class failures
- `absences`: Number of school absences
- `G1`, `G2`, `G3`: First period, second period, and final grades (0–20 scale)

## 7. Conclusion

This data collection exercise demonstrates the practical application of data source identification and evaluation methodologies. By distinguishing between primary and secondary data sources and utilizing appropriate tools, interns gain essential skills for real-world data analysis projects. The identified datasets provide a solid foundation for subsequent analysis, including exploratory data analysis (EDA), feature engineering, and predictive modeling.

**Next Steps:**
1. Download and validate the selected dataset(s)
2. Perform data quality assessment (missing values, outliers)
3. Conduct exploratory data analysis to understand variable distributions
4. Prepare data for machine learning model development