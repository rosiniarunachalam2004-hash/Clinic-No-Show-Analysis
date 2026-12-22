import pandas as pd
import json
import os


class ClinicAnalysis:

    def __init__(self):
        self.df = None
        self.file_name = "KaggleV2-May-2016.csv"
        self.output_folder = "output"
        self.quality_report = {}

    # 1. Load dataset
    def load_data(self):

        try:
            self.df = pd.read_csv(self.file_name)

            print("Dataset loaded successfully")
            print("Total rows:", len(self.df))
            print("Total columns:", len(self.df.columns))

        except FileNotFoundError:
            print("Dataset file not found. Check the file name.")

        except Exception as e:
            print("Error loading dataset:", e)

    # 2. Clean dataset
    def clean_data(self):

        if self.df is None:
            return

        original_rows = len(self.df)

        self.df.columns = self.df.columns.str.strip()

        # Rename original dataset columns
        self.df.rename(columns={
            "Hipertension": "Hypertension",
            "Handcap": "Handicap",
            "SMS_received": "SMS_Received",
            "No-show": "No_show"
        }, inplace=True)

        # Remove duplicate appointments
        before = len(self.df)

        self.df.drop_duplicates(
            subset=["AppointmentID"],
            inplace=True
        )

        duplicates = before - len(self.df)

        # Convert date columns
        self.df["ScheduledDay"] = pd.to_datetime(
            self.df["ScheduledDay"],
            errors="coerce",
            utc=True
        )

        self.df["AppointmentDay"] = pd.to_datetime(
            self.df["AppointmentDay"],
            errors="coerce",
            utc=True
        )

        # Remove invalid dates
        invalid_dates = self.df[
            ["ScheduledDay", "AppointmentDay"]
        ].isna().any(axis=1)

        invalid_date_count = invalid_dates.sum()

        self.df = self.df[~invalid_dates].copy()

        # Handle invalid age
        self.df["Age"] = pd.to_numeric(
            self.df["Age"],
            errors="coerce"
        )

        invalid_age = (
            self.df["Age"].isna()
            | (self.df["Age"] < 0)
            | (self.df["Age"] > 115)
        )

        invalid_age_count = invalid_age.sum()

        self.df.loc[invalid_age, "Age"] = pd.NA

        # Handle missing category values
        self.df["Gender"] = self.df["Gender"].fillna("Unknown")
        self.df["Neighbourhood"] = (
            self.df["Neighbourhood"].fillna("Unknown")
        )

        # Standardise appointment status
        self.df["No_show"] = (
            self.df["No_show"].astype(str).str.strip().str.title()
        )

        self.df = self.df[
            self.df["No_show"].isin(["Yes", "No"])
        ].copy()

        # Calculate waiting days
        self.df["WaitingDays"] = (
            self.df["AppointmentDay"].dt.floor("D")
            - self.df["ScheduledDay"].dt.floor("D")
        ).dt.days

        # Remove negative waiting days
        negative_days = self.df["WaitingDays"] < 0
        negative_count = negative_days.sum()

        self.df = self.df[~negative_days].copy()

        # Create age groups
        self.df["AgeGroup"] = pd.cut(
            self.df["Age"],
            bins=[-1, 17, 29, 44, 59, 115],
            labels=["0-17", "18-29", "30-44", "45-59", "60+"]
        ).astype("object")

        self.df["AgeGroup"] = (
            self.df["AgeGroup"].fillna("Unknown")
        )

        self.quality_report = {
            "Original rows": int(original_rows),
            "Duplicates removed": int(duplicates),
            "Invalid dates removed": int(invalid_date_count),
            "Invalid ages": int(invalid_age_count),
            "Negative waiting days removed": int(negative_count),
            "Final rows": int(len(self.df))
        }

        print("Data cleaning completed")
        print("Final records:", len(self.df))

    # 3. Group-wise analysis
    def group_analysis(self, column):

        result = self.df.groupby(column).agg(
            Total=("No_show", "count"),

            Attended=("No_show",
                      lambda x: (x == "No").sum()),

            No_Show=("No_show",
                     lambda x: (x == "Yes").sum())
        ).reset_index()

        result["No_Show_Percentage"] = (
            result["No_Show"] / result["Total"] * 100
        ).round(2)

        result["Attendance_Percentage"] = (
            result["Attended"] / result["Total"] * 100
        ).round(2)

        return result

    # 4. Overall analysis
    def analyze_data(self):

        total = len(self.df)

        attended = (self.df["No_show"] == "No").sum()

        missed = (self.df["No_show"] == "Yes").sum()

        no_show_percentage = (missed / total) * 100

        attendance_percentage = (attended / total) * 100

        summary = {
            "Total Appointments": int(total),
            "Attended Appointments": int(attended),
            "Missed Appointments": int(missed),

            "No Show Percentage": round(
                no_show_percentage, 2
            ),

            "Attendance Percentage": round(
                attendance_percentage, 2
            ),

            "Average Age": round(
                float(self.df["Age"].mean()), 2
            ),

            "Average Waiting Days": round(
                float(self.df["WaitingDays"].mean()), 2
            )
        }

        # Perform group-wise analysis
        reports = {
            "gender_report.csv":
                self.group_analysis("Gender"),

            "age_group_report.csv":
                self.group_analysis("AgeGroup"),

            "neighbourhood_report.csv":
                self.group_analysis("Neighbourhood"),

            "sms_report.csv":
                self.group_analysis("SMS_Received"),

            "scholarship_report.csv":
                self.group_analysis("Scholarship")
        }

        # Identify numerical insights
        insights = []

        for file_name, report in reports.items():

            eligible = report[
                report["Total"] >= 30
            ]

            if not eligible.empty:

                highest = eligible.sort_values(
                    "No_Show_Percentage",
                    ascending=False
                ).iloc[0]

                insights.append(
                    f"{file_name}: Highest no-show group "
                    f"is {highest.iloc[0]} with "
                    f"{highest['No_Show_Percentage']}%"
                )

        summary["Group Insights"] = insights

        summary["Data Quality"] = self.quality_report

        return summary, reports

    # 5. Business recommendations
    def recommendations(self, summary):

        suggestions = [
            "Send appointment reminders to patients.",
            "Provide an easy appointment rescheduling option.",
            "Review groups with higher no-show percentages.",
            "Understand transportation and scheduling difficulties.",
            "Monitor appointment attendance regularly."
        ]

        return suggestions

    # 6. Save output files
    def save_results(self, summary, reports):

        os.makedirs(
            self.output_folder,
            exist_ok=True
        )

        # Save cleaned dataset
        self.df.to_csv(
            os.path.join(
                self.output_folder,
                "cleaned_data.csv"
            ),
            index=False
        )

        # Save overall report
        report = pd.DataFrame({
            "Status": ["Attended", "No Show"],

            "Count": [
                summary["Attended Appointments"],
                summary["Missed Appointments"]
            ]
        })

        report.to_csv(
            os.path.join(
                self.output_folder,
                "no_show_report.csv"
            ),
            index=False
        )

        # Save group-wise reports
        for file_name, data in reports.items():

            data.to_csv(
                os.path.join(
                    self.output_folder,
                    file_name
                ),
                index=False
            )

        # Add recommendations
        summary["Business Recommendations"] = (
            self.recommendations(summary)
        )

        # Save JSON
        with open(
            os.path.join(
                self.output_folder,
                "summary.json"
            ),
            "w"
        ) as file:

            json.dump(
                summary,
                file,
                indent=4
            )

        # Save text summary
        with open(
            os.path.join(
                self.output_folder,
                "summary.txt"
            ),
            "w"
        ) as file:

            file.write(
                "CLINIC NO-SHOW ANALYSIS\n"
            )

            file.write("=======================\n\n")

            for key, value in summary.items():

                file.write(
                    f"{key}: {value}\n\n"
                )

        print("All reports saved successfully")

    # 7. Run complete project
    def run(self):

        try:

            self.load_data()

            if self.df is None:
                return

            self.clean_data()

            if self.df.empty:
                print("No valid records available")
                return

            summary, reports = self.analyze_data()

            print("\nOVERALL ANALYSIS")

            for key, value in summary.items():

                print(key, ":", value)

            self.save_results(
                summary,
                reports
            )

            print("\nProject completed successfully")

        except Exception as e:

            print("Project error:", e)


# Main program
if __name__ == "__main__":

    project = ClinicAnalysis()

    project.run()
