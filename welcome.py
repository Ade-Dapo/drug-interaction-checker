import pandas as pd
from tqdm import tqdm
import time

def get_patient_data():
    patient_id = input("Enter patient's ID: ")
    name = input("Enter patient's name: ")
    try:
        age = int(input("Enter patient's age: "))
    except ValueError:
        print("Invalid age input. Setting age to 0.")
        age = 0
    current_medications = [m.strip() for m in input("Enter patient's current medications (comma-separated): ").lower().split(",")]

    return {
        "id": patient_id,
        "name": name,
        "age": age,
        "current_medications": current_medications,
    }

# Welcome message
def welcome_message():
    patient_data = get_patient_data()
    print("\nWelcome to the \"Patient Data Management System\"!")

    # Progress bar simulation
    print("\nProcessing Patient Data...")
    for i in tqdm(range(30), desc="Loading"):
        time.sleep(0.1) 

# Display patient data
    print(f"\nPatient ID: {patient_data['id']}")
    print(f"Name: {patient_data['name']}")
    print(f"Age: {patient_data['age']}")
    print(f"Current Medications: {', '.join(patient_data['current_medications'])}")
    return patient_data
# This prevents the code from running automatically when imported
if __name__ == "__main__":
    welcome_message()