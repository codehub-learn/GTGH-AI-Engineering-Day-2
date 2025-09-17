# Create a simple Azure AI Search index and upload documents to it

# Import necessary Azure SDK modules
from azure.search.documents import SearchClient  # Provides access to Azure AI Search service
from azure.core.credentials import AzureKeyCredential  # Used to authenticate with Azure services using a key

# Define the Azure Cognitive Search endpoint and credentials
endpoint = "https://ghgtvectorsearch1.search.windows.net"  # URL of the Azure Search service
key = "xz1PPwRXImXEIWHRDwoCEzo3tRtmXRAwQgUKcwRnddAzSeAIzXv3"  # Admin or query API key (keep this secret!)
index_name = "simple-index"  # Name of the search index to interact with

# Create a SearchClient instance to interact with the specified index
client = SearchClient(endpoint, index_name, AzureKeyCredential(key))

# Define a list of documents to upload to the search index
documents = [
    {"id": "1", "content": "Product X can be returned within 30 days.", "category": "returns"},  # Document about return policy
    {"id": "2", "content": "Product Y is non-refundable.", "category": "returns"}  # Document about non-refundable item
]

# Upload the documents to the Azure Search index
result = client.upload_documents(documents)

# Print the result of the upload operation
print("Upload result:", result)
