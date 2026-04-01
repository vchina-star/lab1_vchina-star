import csv
import sys
import os

def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists, 
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")
    
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)
        
    assignments = []
    
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert numeric fields to floats for calculations
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'],
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })
        return assignments
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)

def evaluate_grades(data):
    """
    Implement your logic here.
    'data' is a list of dictionaries containing the assignment records.
    """

    if not data:
        print("The file is empty, please update with correct values and try again.")
        return
    
    print("\n--- Processing Grades ---")
    
    total_weight = 0
    formative_weight = 0
    summative_weight = 0
    
    formative_score_weighted = 0
    summative_score_weighted = 0

    for item in data:
        # Grade Validation (0-100)
        if not (0 <= item['score'] <= 100):
            print(f"Error: Invalid score found in {item['assignment']}")
            return

        # Weight Tracking
        total_weight += item['weight']
        if (item['group']).lower() == 'formative':
            formative_weight += item['weight']
            formative_score_weighted += (item['score'] * (item['weight'] / 60))
        elif (item['group']).lower() == 'summative':
            summative_weight += item['weight']
            summative_score_weighted += (item['score'] * (item['weight'] / 40))

    # Weight Validation
    if total_weight != 100 or formative_weight != 60 or summative_weight != 40:
        print("Error: Weight totals are incorrect! (Must be 60 Formative / 40 Summative)")
        return

    # GPA Calculation
    total_grade = (formative_score_weighted * 0.6) + (summative_score_weighted * 0.4)
    gpa = (total_grade / 100) * 5.0

    # Pass/Fail Logic
    print(summative_score_weighted)
    passed = formative_score_weighted >= 50 and summative_score_weighted >= 50
    status = "PASSED" if passed else "FAILED"

    print(f"Final Grade: {total_grade:.2f}%")
    print(f"GPA: {gpa:.2f}")
    print(f"Status: {status}")

    # Resubmission Logic
    failed_formatives = [a for a in data if a['group'] == 'Formative' and a['score'] < 50]
    if failed_formatives:
        max_w = max(f['weight'] for f in failed_formatives)
        to_redo = [f['assignment'] for f in failed_formatives if f['weight'] == max_w]
        print(f"Eligible for Resubmission: {', '.join(to_redo)}")

    

if __name__ == "__main__":
    # 1. Load the data
    course_data = load_csv_data()
    
    # 2. Process the features
    evaluate_grades(course_data)

    