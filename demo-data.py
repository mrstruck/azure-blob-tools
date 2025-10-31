import io
import os
import uuid
import base64
import random
import argparse
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient, ContainerClient, BlobBlock, BlobClient, StandardBlobTier

# Create the Parser
parser = argparse.ArgumentParser(description="Script to Populate Container Blob")

# Arguments
parser.add_argument("--storage", type=str, required=True, help="Storage Account Name")
parser.add_argument("--container", type=str, required=True, help="Container Name")
parser.add_argument("--folders", type=int, required=True, help="Number of folders to created in container")
parser.add_argument("--blobs", type=int, required=True, help="Number of blobs to created in container root and in each folder")

# Parse Arguments
args = parser.parse_args()

# TODO: Replace <storage-account-name> with your actual storage account name
account_url = "https://" + args.storage + ".blob.core.windows.net"
credential = DefaultAzureCredential()
container_name = args.container

# Create the BlobServiceClient object
blob_service_client = BlobServiceClient(account_url, credential=credential)

def populate_blob_stream(blob_service_client: BlobServiceClient, container_name: str, folder_name: str, folder_loop: str):
    for i in range(args.blobs):
        blob_name = ""

        factor = random.randint(100, 3000)
        bytes_size = random.randint(100, 2000) * factor

        index_random = base64.b64encode(os.urandom(15)).decode('utf-8', errors='ignore')
        index = index_random.replace("/", "")

        if not folder_name:
            blob_name = "data-" + index + ".txt"
        else:
            blob_name = folder_name + "/data-" + index + ".txt"

        print("Folder Loop: " + folder_loop + ". Blob Upload Loop: " + str(i) + " = Blob Name: " + blob_name + " - Bytes Size: " + str(bytes_size))

        blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)
        input_stream = io.BytesIO(os.urandom(bytes_size))
        up_blob = blob_client.upload_blob(input_stream, blob_type="BlockBlob")

for i in range(args.folders):
    if i < 1:
        folder_name = ""
    else:
        folder_name_random = base64.b64encode(os.urandom(10)).decode('utf-8', errors='ignore')
        folder_name = folder_name_random.replace("/", "")
    
    print("\nFolders Loop: " + str(i) + " - Folder Name: " + folder_name)

    populate_blob_stream(blob_service_client, container_name, folder_name, str(i))