"""
FreshChain AI — Serverless Cloud Deployment Script
Creates or deploys the Azure Function App to resource group 'freshchain-rg'.
Packages the app as a zip bundle and deploys via Azure ZipDeploy REST API.
"""

import os
import sys
import zipfile
import tempfile
from dotenv import load_dotenv

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

def create_deployment_zip() -> str:
    temp_zip = os.path.join(tempfile.gettempdir(), "freshchain_function_app.zip")
    print(f"[1/2] Packaging project into {temp_zip}...")
    
    include_dirs = ["functions", "src", "ml", "data/processed", "data/splits", "dataset"]
    include_files = ["function_app.py", "host.json", "requirements.txt"]
    
    with zipfile.ZipFile(temp_zip, "w", zipfile.ZIP_DEFLATED) as zipf:
        for file in include_files:
            file_path = os.path.join(PROJECT_ROOT, file)
            if os.path.exists(file_path):
                zipf.write(file_path, file)
                print(f"  + Added file: {file}")
                
        for dir_name in include_dirs:
            dir_path = os.path.join(PROJECT_ROOT, dir_name)
            if os.path.exists(dir_path):
                for root, _, files in os.walk(dir_path):
                    for file in files:
                        if not file.endswith((".pyc", ".git", ".log")) and "__pycache__" not in root:
                            full_path = os.path.join(root, file)
                            rel_path = os.path.relpath(full_path, PROJECT_ROOT)
                            zipf.write(full_path, rel_path)
        print("  + Added modules: functions, src, ml, and model assets")
        
    print(f"[2/2] Bundle ready ({round(os.path.getsize(temp_zip) / (1024 * 1024), 2)} MB)")
    return temp_zip

if __name__ == "__main__":
    create_deployment_zip()
