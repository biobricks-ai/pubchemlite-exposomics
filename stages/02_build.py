import pandas as pd
import os
import glob
import sys

def build_brick():
    # Find the downloaded file
    files = glob.glob("download/PubChemLite_exposomics_*.csv.gz")
    if not files:
        # Try uncompressed
        files = glob.glob("download/PubChemLite_exposomics_*.csv")
    
    if not files:
        print("Error: No PubChemLite file found in download/")
        sys.exit(1)
        
    input_file = files[0]
    print(f"Processing {input_file}...")
    
    # Read CSV
    try:
        df = pd.read_csv(input_file)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)
        
    print(f"Loaded {len(df)} rows.")
    
    # Clean column names
    df.columns = [c.lower().replace(' ', '_').replace('-', '_') for c in df.columns]
    
    # Standardize common chemical columns if present
    # Usually: cid, isosmiles, inchi, inchikey
    
    # Write to parquet
    output_path = "brick/data.parquet"
    df.to_parquet(output_path, index=False)
    print(f"Wrote to {output_path}")

if __name__ == "__main__":
    os.makedirs("brick", exist_ok=True)
    build_brick()
