import requests
import os
import sys

def download_data():
    record_id = "17205446"
    api_url = f"https://zenodo.org/api/records/{record_id}"
    
    print(f"Fetching metadata from {api_url}")
    response = requests.get(api_url)
    response.raise_for_status()
    data = response.json()
    
    # Find the PubChemLite csv or csv.gz file
    files = data.get('files', [])
    target_file = None
    for f in files:
        if 'PubChemLite_exposomics' in f['key'] and (f['key'].endswith('.csv') or f['key'].endswith('.csv.gz')):
            target_file = f
            break
    
    if not target_file:
        print("Error: Could not find PubChemLite_exposomics CSV file in Zenodo record.")
        sys.exit(1)
        
    download_url = target_file['links']['self']
    filename = target_file['key']
    output_path = os.path.join("download", filename)
    
    print(f"Downloading {filename} from {download_url}")
    
    with requests.get(download_url, stream=True) as r:
        r.raise_for_status()
        with open(output_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
                
    print(f"Downloaded to {output_path}")

if __name__ == "__main__":
    os.makedirs("download", exist_ok=True)
    download_data()
