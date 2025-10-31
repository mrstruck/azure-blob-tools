# Tools for Azure container blob details

<p>These scripts are used to retrieve details of blob containers, such as the number of blobs and total size (container-details.py), and to create a fake data volume for lab or demo purposes (demo-data.py).</p>

## Requirements
- Python 3 and pip 3
- Azure CLI

## Install dependencies
    pip install -r requirements.txt

## Run script to get container details (Total of blobs and total size)
    az login
    python3 container-details.py --storage STORAGE_NAME --container CONTAINER_NAME

### Output example:
    Details of container: CONTAINER_NAME
    Blobs Count: 44540
    Total Size: 67.53 Gb
    Total Size in bytes: 72505613735

## Run script to create random data in container blob (for labs or demos)
    az login
    python3 demo-data.py --storage STORAGE_NAME --container CONTAINER_NAME --folders 20 --blobs 1000

### Parameters:
- --folders = number of subdirectories to create.

- --blobs = number of blobs to create in root directory and each subdirectories.

### Output example:
    Folders Loop: 0 - Folder Name:
    Folder Loop: 0. Blob Upload Loop: 0 = Blob Name: data-+03cova79iZNVhBA7v49.txt - Bytes Size: 531854
    Folder Loop: 0. Blob Upload Loop: 1 = Blob Name: data-0DsOn53keByRw36WxgQP.txt - Bytes Size: 3564792
    
    Folders Loop: 1 - Folder Name: mrVVM8n5DB3c2A==
    Folder Loop: 1. Blob Upload Loop: 0 = Blob Name: mrVVM8n5DB3c2A==/data-pbgU4aZj6o7t2Nd8MrQ0.txt - Bytes Size: 2888655
    Folder Loop: 1. Blob Upload Loop: 1 = Blob Name: mrVVM8n5DB3c2A==/data-p97RL0SSWB8L2GXZj9r.txt - Bytes Size: 459330

