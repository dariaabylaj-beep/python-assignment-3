import os
import csv
import json


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found. Please download the file from LMS.")
            return False

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
            self.students = []
        except Exception as e:
            print(f"Error while reading file: {e}")
            self.students = []
        return self.students

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("------------------------------")
        for row in self.students[:n]:
            print(
                f"{row.get('student_id', 'N/A')} | "
                f"{row.get('age', 'N/A')} | "
                f"{row.get('gender', 'N/A')} | "
                f"{row.get('country', 'N/A')} | "
                f"GPA: {row.get('GPA', 'N/A')}"
            )
        print("------------------------------")


class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        gpas = []
        high_performers = 0
        valid_students = []

        for student in self.students:
            try:
                gpa = float(student['GPA'])
                study_hours = float(student['study_hours_per_day'])

                gpas.append(gpa)
                valid_students.append(student)

                if gpa > 3.5:
                    high_performers += 1

            except ValueError:
                print(
                    f"Warning: could not convert value for student "
                    f"{student.get('student_id', 'UNKNOWN')} — skipping row."
                )
                continue
            except KeyError as e:
                print(
                    f"Warning: missing column {e} for student "
                    f"{student.get('student_id', 'UNKNOWN')} — skipping row."
                )
                continue

        if not gpas:
            self.result = {
                "analysis": "GPA Statistics",
                "total_students": len(self.students),
                "average_gpa": 0,
                "max_gpa": 0,
                "min_gpa": 0,
                "high_performers": 0
            }
            return self.result

        high_gpa_students = list(filter(lambda s: float(s['GPA']) > 3.8, valid_students))
        gpa_values = list(map(lambda s: float(s['GPA']), valid_students))
        hard_workers = list(filter(lambda s: float(s['study_hours_per_day']) > 4, valid_students))

        print("------------------------------")
        print("Lambda / Map / Filter")
        print("------------------------------")
        print(f"Students with GPA > 3.8 : {len(high_gpa_students)}")
        print(f"GPA values (first 5) : {gpa_values[:5]}")
        print(f"Students studying > 4 hrs : {len(hard_workers)}")
        print("------------------------------")

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": high_performers
        }
        return self.result

    def print_results(self):
        print("------------------------------")
        print("GPA Analysis")
        print("------------------------------")
        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA : {self.result['average_gpa']}")
        print(f"Highest GPA : {self.result['max_gpa']}")
        print(f"Lowest GPA : {self.result['min_gpa']}")
        print(f"Students GPA>3.5 : {self.result['high_performers']}")
        print("------------------------------")
        print("==============================")
        print("ANALYSIS RESULT")
        print("==============================")
        print(f"Analysis : {self.result['analysis']}")
        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA : {self.result['average_gpa']}")
        print(f"Highest GPA : {self.result['max_gpa']}")
        print(f"Lowest GPA : {self.result['min_gpa']}")
        print(f"High performers : {self.result['high_performers']}")
        print("==============================")


class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving file: {e}")


def main():
    fm = FileManager("students.csv")

    if not fm.check_file():
        print("Stopping program.")
        return

    fm.create_output_folder()

    dl = DataLoader("students.csv")
    dl.load()

    if not dl.students:
        print("No data loaded. Stopping program.")
        return

    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, "output/result.json")
    saver.save_json()


if __name__ == "__main__":
    main()