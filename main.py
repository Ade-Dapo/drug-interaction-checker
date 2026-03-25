# from welcome import welcome_message as run_welcome
# from checker import load_database, check_interactions, display_results

# patient_data = run_welcome()
# db = load_database("drug_database/drug_interaction.json")
# results = check_interactions(patient_data["current_medications"], db)
# display_results(patient_data["name"], results)

from welcome import welcome_message as run_welcome
from checker import load_database, check_interactions, display_results

def main():
    # 1. Run welcome and get the dictionary back
    patient_data = run_welcome()
    
    # 2. Load the database
    # Make sure this path is correct relative to where you run main.py
    db = load_database("drug_database/drug_interaction.json")
    
    # 3. Check for interactions
    results = check_interactions(patient_data["current_medications"], db)
    
    # 4. Show results
    display_results(patient_data["name"], results)

if __name__ == "__main__":
    main()