
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SHEETDB_API_URL = os.getenv("SHEETDB_API_URL")
SHEETDB_API_TOKEN = os.getenv("SHEETDB_API_TOKEN")

if not SHEETDB_API_URL:
    raise ValueError("SheetDB API URL missing in .env")

# Function to append candidate record
def append_candidate_record(name, email, role, status="Verified"):

    print(f"[SheetDB Ingestion] Preparing row payload for: {name}")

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

    # API request headers
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    # Add authentication if configured
    if SHEETDB_API_TOKEN:
        headers["Authorization"] = f"Bearer {SHEETDB_API_TOKEN}"

    try:
        # Send POST request
        response = requests.post(
            SHEETDB_API_URL,
            json=payload,
            headers=headers,
            timeout=10
        )

        print(f"[SheetDB Ingestion] HTTP Status Code: {response.status_code}")

        # Check successful response
        if response.status_code == 201:
            print("[SheetDB Ingestion] Record appended successfully!")
            print("API Response:", response.json())
            return response.json()

        else:
            print(f"[SheetDB Failure] Error payload: {response.text}")
            return None

    except Exception as e:
        print(f"[SheetDB Exception] Network/API Error: {e}")
        return None

# Main execution
if __name__ == "__main__":

    append_candidate_record(
        name="Samrat Mudusu",
        email="samrat@example.com",
        role="GenAI Systems Engineer"
    )