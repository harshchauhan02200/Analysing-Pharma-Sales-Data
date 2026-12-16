# Analysing-Pharma-Sales-Data

💊 Pharmaceutical Sales Data Analysis Using Python

project url:- https://roadmap.sh/projects/pharmaceutical-sales-data


📌 Project Overview

This project focuses on analyzing historical pharmaceutical sales data to identify sales patterns, understand drug category performance, and explore seasonal trends in medicine demand.

Using Python, Pandas, and Matplotlib, I performed Exploratory Data Analysis (EDA) on pharmaceutical sales records to extract meaningful insights and answer business-related questions.

The analysis focuses on total sales, average daily sales, monthly performance, yearly trends, and respiratory drug demand.

🎯 Project Objectives

Analyze historical pharmaceutical sales data.

Identify the highest-selling drug categories.

Compare sales performance across different months and years.

Calculate average daily sales for each drug category.

Analyze seasonal sales patterns of respiratory medicines.

Present findings through meaningful data visualizations.

🛠️ Technologies & Tools Used

Technology

Purpose

Python

Data analysis and programming

Pandas

Data cleaning and manipulation

Matplotlib

Data visualization

Jupyter Notebook

Interactive analysis

Git & GitHub

Version control and project hosting

📂 Dataset Information

Dataset: Pharmaceutical Sales Data
Source: Kaggle – Pharma Sales Data

Download Dataset from Kaggle

The dataset contains daily pharmaceutical sales records across different ATC drug categories.

Main Dataset Columns

Column

Description

datum

Daily sales date

M01AB

Anti-inflammatory drug category

M01AE

Anti-inflammatory drug category

N02BA

Analgesic and antipyretic category

N02BE

Analgesic and antipyretic category

N05B

Anxiolytic drug category

N05C

Hypnotic and sedative category

R03

Respiratory drug category

R06

Antihistamine drug category

Note: The supplied daily dataset contains eight aggregated ATC category columns. It does not provide individual drug brand-level sales, so brand-level analysis cannot be performed using this file.

🔍 Project Workflow

1. Data Loading

Imported the CSV dataset using Pandas.

Loaded the data into a DataFrame.

Examined the initial records.

2. Data Exploration

Checked the dataset dimensions.

Examined column names and data types.

Identified missing values.

Checked duplicate records.

3. Data Preparation

Converted the date column into datetime format.

Sorted records chronologically.

Converted drug category columns into numeric data types.

Prepared the dataset for analysis.

4. Exploratory Data Analysis

Performed calculations using Pandas functions such as:

sum()

mean()

groupby()

sort_values()

nlargest()

idxmax()

Date filtering and extraction.

5. Data Visualization

Created charts using Matplotlib to understand sales performance and trends.

📊 Business Questions & Analysis

The project addresses the following business questions:

1. What are the total sales quantities for each drug category (ATC code)?

Calculated the overall sales quantity for each drug category to identify the highest-performing categories.

2. Which individual drug brands have the highest total sales?

Reviewed the availability of brand-level information. The supplied daily dataset contains aggregated ATC categories rather than individual drug brands, so individual brand rankings cannot be determined.

3. Which three drugs have the highest sales in January 2015, July 2016, and September 2017?

Filtered the dataset for the specified months and identified the top three ATC categories by total sales quantity for each period.

4. Which drug has sold the most often in 2017?

Filtered the dataset for 2017 and identified the category with the highest total sales quantity.

5. Which drug category has the highest average daily sales?

Calculated the average daily sales for each category and compared their performance.

6. Are respiratory drugs (R03) sold more during specific months?

Analyzed monthly average sales of respiratory drugs to identify potential seasonal demand patterns.

📈 Visualizations

The analysis includes:

Total sales by ATC category – Bar Chart.

Top-performing ATC categories – Horizontal Bar Chart.

Average daily sales by category – Bar Chart.

Monthly respiratory drug sales – Line Chart.

💡 Key Learning Outcomes

Through this project, I gained practical experience in:

Working with real-world CSV datasets.

Data exploration and preparation using Pandas.

Handling date and numeric data types.

Applying filtering, sorting, and aggregation techniques.

Performing time-based sales analysis.

Creating meaningful visualizations using Matplotlib.

Translating analytical results into business insights.

⚙️ Installation & Setup
