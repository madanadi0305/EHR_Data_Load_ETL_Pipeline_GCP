import csv
import json
import random
import os
from datetime import datetime
from faker import Faker
# Import the Google Cloud Storage client
from google.cloud import storage

# Initialize Faker
fake = Faker()

# Medical lists for realistic EHR data
BLOOD_TYPES = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
DIAGNOSES = [
    "Essential Hypertension",
    "Type 2 Diabetes Mellitus",
    "Hyperlipidemia",
    "Acute Bronchitis",
    "Asthma",
    "Gastroesophageal Reflux Disease (GERD)",
    "Major Depressive Disorder",
    "Osteoarthritis",
]
MEDICATIONS = [
    "Lisinopril 10mg QD",
    "Metformin 500mg BID",
    "Atorvastatin 20mg QD",
    "Albuterol HFA inhaler PRN",
    "Omeprazole 20mg QD",
    "Sertraline 50mg QD",
    "Amlodipine 5mg QD",
]


def generate_ehr_record():
    """Generates a single patient EHR record containing PII and medical data."""
    profile = fake.profile()
    gender = profile["sex"]
    systolic = random.randint(110, 145)
    diastolic = random.randint(70, 95)

    return {
        "Patient_ID": fake.uuid4(),
        "First_Name": fake.first_name_male() if gender == "M" else fake.first_name_female(),
        "Last_Name": fake.last_name(),
        "SSN": fake.ssn(),
        "DOB": profile["birthdate"].strftime("%Y-%m-%d"),
        "Gender": gender,
        "Address": profile["address"].replace("\n", ", "),
        "Phone_Number": fake.phone_number(),
        "Email": profile["mail"],
        "Blood_Type": random.choice(BLOOD_TYPES),
        "Height_cm": random.randint(150, 195),
        "Weight_kg": round(random.uniform(50.0, 110.0), 1),
        "Blood_Pressure": f"{systolic}/{diastolic}",
        "Heart_Rate_BPM": random.randint(60, 100),
        "Primary_Diagnosis": random.choice(DIAGNOSES),
        "Prescribed_Medication": random.choice(MEDICATIONS),
        "Allergies": random.choice(["Penicillin", "Sulfa drugs", "Peanuts", "Latex"]) if random.random() > 0.7 else "No Known Drug Allergies (NKDA)",
        "Visit_Date": fake.date_between(start_date="-2y", end_date="today").strftime("%Y-%m-%d"),
        "Facility_Name": f"{fake.city()} General Hospital",
        "Attending_Physician": f"Dr. {fake.last_name()}",
    }


def save_to_csv(data, filename):
    """Saves the generated records into a local CSV file."""
    if not data:
        return
    keys = data[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(data)
    print(f"✅ Successfully saved {len(data)} records locally to '{filename}'")


def upload_to_gcs(local_file_path, bucket_name, gcs_blob_name):
    """Uploads a local file to a Google Cloud Storage bucket."""
    try:
        # Implicitly uses environment variable GOOGLE_APPLICATION_CREDENTIALS
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(gcs_blob_name)

        print(f"Uploading {local_file_path} to gs://{bucket_name}/{gcs_blob_name}...")
        blob.upload_from_filename(local_file_path)
        print("🚀 Upload complete!")
    except Exception as e:
        print(f"❌ Failed to upload to GCS: {e}")


# --- Execution ---
if __name__ == "__main__":
    # --- CONFIGURATION ---
    NUM_RECORDS = 100
    LOCAL_FILENAME = "ehr_dataset.csv"
    GCS_BUCKET_NAME = "ehr-data-bucket"  # <--- Change this to your actual GCS bucket
    
    # FIXED: Appended the filename to the target prefix path so GCS knows what to name the file
    GCS_BLOB_NAME = f"ehr-data-folder/{LOCAL_FILENAME}"  
    # ---------------------

    print(f"Generating {NUM_RECORDS} fake EHR records...")
    ehr_data = [generate_ehr_record() for _ in range(NUM_RECORDS)]

    # 1. Save locally
    save_to_csv(ehr_data, LOCAL_FILENAME)

    # 2. Upload to GCS
    upload_to_gcs(LOCAL_FILENAME, GCS_BUCKET_NAME, GCS_BLOB_NAME)
