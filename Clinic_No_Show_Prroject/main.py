# Clinic No Show Analysis Project

import pandas as pd
import json
import os


class ClinicAnalysis:

    def __init__(self):
        self.df = None
        self.file_name = "KaggleV2-May-2016.csv"

    # Load dataset
    def load_data(self):

        try:
            self.df = pd.read_csv(self.file_name)

            print("Dataset loaded successfully")
            print("Rows:", len(self.df))
            print("Columns:", len(self.df.columns))

        except FileNotFoundError:
            print("Dataset file not found")

    # Clean dataset
    def clean_data(self):

        self.df.columns = self.df.columns.str.strip()

        self.df = self.df.drop_duplicates()

        self.df["Age"] = pd.to_numeric(
            self.df["Age"], errors="coerce"
        )

        self.df = self.df[self.df["Age"] >= 0]
        self.df = self.df[self.df["Age"] <= 120]

        self.df["ScheduledDay"] = pd.to_datetime(
            self.df["ScheduledDay"], errors="coerce"
        )

        self.df["AppointmentDay"] = pd.to_datetime(
            self.df["AppointmentDay"], errors="coerce"
        )

        self.df["WaitingDays"] = (
            self.df["AppointmentDay"] - self.df["ScheduledDay"]
        ).dt.days

        print("Data cleaning completed")

    # Analyze data
    def analyze_data(self):

        total = len(self.df)

        attended = (self.df["No-show"] == "No").sum()

        missed = (self.df["No-show"] == "Yes").sum()

        if total > 0:
            percentage = (missed / total) * 100
        else:
            percentage = 0

        average_age = self.df["Age"].mean()

        average_waiting = self.df["WaitingDays"].mean()

        print("\nPROJECT SUMMARY")

        print("Total appointments:", total)
        print("Attended appointments:", attended)
        print("Missed appointments:", missed)
        print("No show percentage:", round(percentage, 2))
        print("Average age:", round(average_age, 2))
        print("Average waiting days:", round(average_waiting, 2))

        summary = {
            "Total Appointments": int(total),
            "Attended": int(attended),
            "Missed": int(missed),
            "No Show Percentage": round(percentage, 2),
            "Average Age": round(average_age, 2),
            "Average Waiting Days": round(average_waiting, 2)
        }

        return summary

    # Save CSV files
    def save_csv(self):

        self.df.to_csv(
            "output/cleaned_data.csv",
            index=False
        )

        result = self.df["No-show"].value_counts()

        result.to_csv("output/no_show_report.csv")

        print("CSV files saved")

    # Save JSON file
    def save_json(self, summary):

        with open("output/summary.json", "w") as file:

            json.dump(summary, file, indent=4)

        print("JSON file saved")

    # Save text file
    def save_text(self, summary):

        with open("output/summary.txt", "w") as file:

            file.write("CLINIC NO SHOW ANALYSIS\n")
            file.write("-----------------------\n")

            for key in summary:
                file.write(key + ": " + str(summary[key]) + "\n")

        print("Text file saved")

    # Run project
    def run(self):

        try:

            os.makedirs("output", exist_ok=True)

            self.load_data()

            if self.df is None:
                return

            self.clean_data()

            summary = self.analyze_data()

            self.save_csv()

            self.save_json(summary)

            self.save_text(summary)

            print("\nProject completed successfully!")

        except Exception as error:

            print("Error:", error)


# Main program

obj = ClinicAnalysis()

obj.run()