import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SHEETDB_API_URL = os.getenv("SHEETDB_API_URL")
SHEETDB_API_TOKEN = os.getenv("SHEETDB_API_TOKEN")

if not SHEETDB_API_URL:
    raise ValueError("SheetDB API URL missing in .env")

# API headers
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

if SHEETDB_API_TOKEN:
    headers["Authorization"] = f"Bearer {SHEETDB_API_TOKEN}"


# Function to check duplicate email IDs
def check_duplicate_email(email):

    response = requests.get(
        SHEETDB_API_URL,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    records = response.json()

    if not isinstance(records, list):
        raise ValueError("Invalid API response")

    for record in records:
        existing_email = str(
            record.get("Email", "")
        ).strip().lower()

        if existing_email == email.strip().lower():
            return True

    return False


# Function to append candidate record
def append_candidate_record(name, email, role, status="Verified"):

    email = email.strip().lower()

    if not email:
        print("[Validation Error] Email cannot be empty.")
        return None

    print(f"[SheetDB Ingestion] Preparing record for: {name}")

    try:

        # Check duplicate email
        if check_duplicate_email(email):
            print("[Duplicate Email] Email ID already exists!")
            print("[SheetDB Ingestion] Record rejected.")
            return None

        print("[Email Validation] New email ID accepted.")

        # Prepare JSON payload
        payload = {
            "mode": "RAW",
            "data": [
                {
                    "Name": name,
                    "Email": email,
                    "Role": role,
                    "Status": status
                }
            ]
        }

        # Send POST request
        response = requests.post(
            SHEETDB_API_URL,
            json=payload,
            headers=headers,
            timeout=10
        )

        print(f"HTTP Status Code: {response.status_code}")

        if response.status_code == 201:
            print("[SheetDB Ingestion] Record appended successfully!")
            print("API Response:", response.json())
            return response.json()

        else:
            print("[SheetDB Failure]", response.text)
            return None

    except Exception as e:
        print(f"[SheetDB Exception] {e}")
        return None


# Main execution
if __name__ == "__main__":

    append_candidate_record(
        name="Rajj11 Mudusu",
        email="rajasri333@example.com",
        role="GenAI Systems Engineer"
    )