#!/usr/bin/env python3
"""
Script to check if an artifact exists in Nexus Repository
"""

import requests
import json
import os

def check_artifact_exists(nexus_url, username, password, repository, group_id, artifact_id, version):
    """
    Check if a specific artifact exists in Nexus
    """
    # Construct the artifact path (Maven format)
    artifact_path = f"{group_id.replace('.', '/')}/{artifact_id}/{version}"

    url = f"{nexus_url}/repository/{repository}/{artifact_path}/"

    try:
        response = requests.get(url, auth=(username, password))

        if response.status_code == 200:
            print(f"✅ Artifact exists: {group_id}:{artifact_id}:{version}")
            return True
        elif response.status_code == 404:
            print(f"❌ Artifact not found: {group_id}:{artifact_id}:{version}")
            return False
        else:
            print(f"❌ Error checking artifact: {response.status_code} - {response.text}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False

def main():
    # Configuration - update these values or use environment variables
    NEXUS_URL = os.getenv("NEXUS_URL", "http://localhost:8081")
    USERNAME = os.getenv("NEXUS_USERNAME", "admin")
    PASSWORD = os.getenv("NEXUS_PASSWORD", "cHinecherem_1997")  # Change this to your actual password

    # Artifact details
    REPOSITORY = os.getenv("NEXUS_REPOSITORY", "manual-uploads")  # or your hosted repository name
    GROUP_ID = os.getenv("ARTIFACT_GROUP_ID", "com.example")
    ARTIFACT_ID = os.getenv("ARTIFACT_ID", "my-app")
    VERSION = os.getenv("ARTIFACT_VERSION", "1.0.0")

    exists = check_artifact_exists(NEXUS_URL, USERNAME, PASSWORD, REPOSITORY, GROUP_ID, ARTIFACT_ID, VERSION)

    if exists:
        print("\n🎉 Artifact is ready for deployment!")
    else:
        print("\n⚠️  Artifact not found. Check your build pipeline.")

if __name__ == "__main__":
    main()
