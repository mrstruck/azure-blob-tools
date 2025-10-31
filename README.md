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

## Run script to create random data in container blob (for labs or demos)
    az login
    python3 new-populate.py --storage STORAGE_NAME --container CONTAINER_NAME --folders 20 --blobs 1000

### Parameters:
- --folders = number of subdirectories to create.
- --blobs = number of blobs to create in each root directorie and subdirectories.