# Clinic No-Show Analysis Project

## 1. About the Project

This is my Python project called **Clinic No-Show Analysis**.

In this project, I used a medical appointment dataset to check how many patients attended their appointments and how many patients missed them.

I used Python and Pandas to read the data, clean it and perform some basic analysis. Finally, I saved the results in different file formats.

## 2. Objectives

The main purpose of this project is:

- To load the medical appointment dataset.
- To clean the data and remove duplicate records.
- To check and remove invalid age values.
- To calculate the waiting days between booking and appointment.
- To find the number of attended and missed appointments.
- To calculate the no-show percentage.
- To save the results in CSV, JSON and TXT files.

## 3. Tools Used

- Python
- Pandas
- JSON
- OS Module
- VS Code

## 4. Dataset Details

**Dataset Name:** KaggleV2-May-2016.csv

I used a medical appointment dataset for this project.

It contains details such as:

- Patient ID
- Gender
- Age
- Scheduled Day
- Appointment Day
- Neighbourhood
- Scholarship
- Hypertension
- Diabetes
- Alcoholism
- Handicap
- SMS Received
- No-show status

## 5. Project Folder Structure

My project contains the following files and folders:

```text
Clinic_No_Show_Project/
│
├── main.py
├── KaggleV2-May-2016.csv
│
├── output/
│   ├── cleaned_data.csv
│   ├── no_show_report.csv
│   ├── summary.json
│   └── summary.txt
│
└── README.md
```

## 6. Working Process

**Step 1: Loading the Dataset**

I used Pandas `read_csv()` to load the dataset into Python.

**Step 2: Cleaning the Data**

- Removed duplicate records.
- Converted the Age column into numeric format.
- Removed invalid age values.
- Converted date columns into date format.
- Created a new column called WaitingDays.

**Step 3: Data Analysis**

After cleaning the data, I calculated:

- Total appointments.
- Attended appointments.
- Missed appointments.
- No-show percentage.
- Average patient age.
- Average waiting days.

**Step 4: Saving the Results**

I saved the results in an output folder.

The output folder contains:

- `cleaned_data.csv` – Contains the cleaned dataset.
- `no_show_report.csv` – Contains attended and missed appointment counts.
- `summary.json` – Contains the analysis summary in JSON format.
- `summary.txt` – Contains the summary in text format.

## 7. Exception Handling

I used try and except blocks to handle errors in my project.

- FileNotFoundError – Used when the dataset file is not available.
- Exception – Used to handle other unexpected errors.

## 8. OOP Concepts Used

I created a class called `ClinicAnalysis` for this project.

I divided the work into different methods:

- `load_data()` – Loads the dataset.
- `clean_data()` – Cleans the data.
- `analyze_data()` – Performs the analysis.
- `save_csv()` – Saves CSV files.
- `save_json()` – Saves the JSON file.
- `save_text()` – Saves the text file.
- `run()` – Runs the complete project.

## 9. How to Run the Project

1. Install Python on your system.
2. Open the project folder in VS Code.
3. Install Pandas using the terminal:

```bash
pip install pandas
```

4. Keep the CSV dataset and main.py in the same folder.
5. Run the following command:

```bash
python main.py
```

6. After running the program, check the output folder to see the generated files.

## 10. Output

When I run the program, it displays:

- Dataset loaded successfully.
- Total number of rows and columns.
- Data cleaning completed.
- Appointment analysis details.
- CSV, JSON and text file saving messages.
- Project completed successfully.

## 11. Conclusion

Through this project, I learned how to work with a real dataset using Python.

I also got practical experience in Pandas, data cleaning, basic data analysis, classes, exception handling and saving data into different file formats.

This project helped me understand how Python can be used to analyse medical appointment data.