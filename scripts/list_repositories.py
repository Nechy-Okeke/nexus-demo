
#!/usr/bin/env python3
"""
Script to list all repositories in Nexus Repository
"""

import requests
import json
import os

def list_repositories(nexus_url, username, password):
    """
    List all repositories in Nexus
    """
    url = f"{nexus_url}/service/rest/v1/repositories"

    try:
        response = requests.get(url, auth=(username, password))

        if response.status_code == 200:
            repositories = response.json()
            print("📋 Nexus Repositories:")
            print("-" * 50)

            for repo in repositories:
                print(f"Name: {repo['name']}")
                print(f"Type: {repo['type']}")
                print(f"Format: {repo['format']}")
                print(f"URL: {repo['url']}")
                print("-" * 30)

            return repositories
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return None

def main():
    # Configuration - update these values or use environment variables
    NEXUS_URL = os.getenv("NEXUS_URL", "http://localhost:8081")
    USERNAME = os.getenv("NEXUS_USERNAME", "admin")
    PASSWORD = os.getenv("NEXUS_PASSWORD", "cHinecherem_1997")  # Change this to your actual password

    repositories = list_repositories(NEXUS_URL, USERNAME, PASSWORD)

    if repositories:
        print(f"\n✅ Found {len(repositories)} repositories")
    else:
        print("\n❌ Failed to retrieve repositories")

if __name__ == "__main__":
    main()
