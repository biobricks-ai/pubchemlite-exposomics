import pandas as pd
import os
import json
import sys

def test_brick():
    print("Running brick tests...")
    
    # Check parquet
    if not os.path.exists("brick/data.parquet"):
        print("Error: brick/data.parquet not found")
        sys.exit(1)
        
    try:
        df = pd.read_parquet("brick/data.parquet")
        print(f"Parquet loaded. Shape: {df.shape}")
        if df.empty:
            print("Error: DataFrame is empty")
            sys.exit(1)
    except Exception as e:
        print(f"Error reading parquet: {e}")
        sys.exit(1)

    # Check metadata
    required_meta = ["brick.jsonld", "provenance.jsonld", "datapackage.json"]
    for m in required_meta:
        path = os.path.join(".bb", m)
        if not os.path.exists(path):
            print(f"Error: Metadata file {path} not found")
            sys.exit(1)
        
        try:
            with open(path, 'r') as f:
                json.load(f)
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON in {path}: {e}")
            sys.exit(1)
            
    print("All tests passed!")

if __name__ == "__main__":
    test_brick()
