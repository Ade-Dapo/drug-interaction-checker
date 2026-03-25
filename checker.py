import json
import pandas as pd
from itertools import combinations
import time
from tqdm import tqdm

#create a checker for drug interactions using the user's inputed medications and a drug interaction database
def load_database(file_path):
    with open(file_path, 'r') as file:
        drug_interactions = json.load(file)
        data = pd.DataFrame(drug_interactions['interactions'])
    data[["drug_a", "drug_b"]] = pd.DataFrame(
        data.apply(lambda r: sorted([r["drug_a"], r["drug_b"]]), axis=1).tolist(), index=data.index)    
    return data

def check_interactions(medications, db):
    medications = [m.strip().lower() for m in medications]

    if len(medications) < 2:
        print("Patient is on fewer than 2 medications — no pairs to check.")
        return pd.DataFrame()
    
    pairs = list(combinations(medications, 2))
    pairs_df = pd.DataFrame(pairs, columns=["drug_a", "drug_b"])
    pairs_df[["drug_a", "drug_b"]] = pd.DataFrame(
        pairs_df.apply(lambda r: sorted([r["drug_a"], r["drug_b"]]), axis=1).tolist()
    )

    results = pairs_df.merge(db, on=["drug_a", "drug_b"], how="inner")
    if not results.empty:
        severity_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
        results["priority"] = results["severity"].map(severity_order)
        results = results.sort_values("priority").drop(columns="priority")
        return results

def display_results(patient_name, results):
    print(f"\n--- Interaction Report for {patient_name.upper()} ---")

    # Progress bar simulation
    print("\nProcessing Patient Data...")
    for i in tqdm(range(30), desc="Loading"):
        time.sleep(0.05) 
    if results.empty:
        print("No known interactions found.")
        return
    for _, row in results.iterrows():
        severity = row['severity'].upper()
        icon = "🔴" if severity == "HIGH" else "🟡" if severity == "MEDIUM" else "🔵"
        
        print(f"\n{icon} [{severity}] {row['drug_a'].title()} + {row['drug_b'].title()}")
        print(f"   Effect:     {row['effect']}")
        print(f"   Management: {row['management']}")