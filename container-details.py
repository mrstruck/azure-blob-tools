import argparse
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient, ContainerClient, BlobBlock, BlobClient, StandardBlobTier

# Create the Parser
parser = argparse.ArgumentParser(description="Script to Get Container Details")

# Arguments
parser.add_argument("--storage", type=str, required=True, help="Storage Account Name")
parser.add_argument("--container", type=str, required=True, help="Container Name")

# Parse Arguments
args = parser.parse_args()

# Storage Details Variables
account_url = "https://" + args.storage + ".blob.core.windows.net"
container_name = args.container

# If you are not running this script on a VM with a managed identity, run the az login command first. 
# Don't forget to grant permissions to the managed identity or user (az login) on the storage account.
credential = DefaultAzureCredential() 

# Create the BlobServiceClient object
blob_service_client = BlobServiceClient(account_url, credential=credential)

# Get all blob sizes
def get_blobs(blob_service_client: BlobServiceClient, container_name):
    container_client = blob_service_client.get_container_client(container=container_name)
    blob_count = 0
    blob_bytes = 0

    blob_list = container_client.list_blobs()

    for blob in blob_list:
        blob_count += 1
        blob_bytes += blob.size

    converted_size = convert_size(blob_bytes)

    print("Details of container: " + container_name + "\nBlobs Count: " + str(blob_count) + "\nTotal Size: " + converted_size + "\nTotal Size in bytes: " + str(blob_bytes))

def convert_size(size_in_bytes):
    units = ['Bytes', 'Kb', 'Mb', 'Gb', 'Tb']
    index = 0
    size = float(size_in_bytes)
    
    while size >= 1024 and index < len(units) - 1:
        size /= 1024
        index += 1
    
    return f"{size:.2f} {units[index]}"

get_blobs(blob_service_client, container_name)