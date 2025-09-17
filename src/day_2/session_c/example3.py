# Search for documents in an Azure Cognitive Search index

# Import required modules from the Azure SDK
from azure.search.documents import SearchClient  # Used to interact with Azure Cognitive Search indexes
from azure.core.credentials import AzureKeyCredential  # Provides authentication using an API key

# Credentials
endpoint = "https://ghgtvectorsearch1.search.windows.net"  # The endpoint URL of your Azure Search service
key = "xz1PPwRXImXEIWHRDwoCEzo3tRtmXRAwQgUKcwRnddAzSeAIzXv3"  # Your Azure Search API key (keep this private!)
index_name = "simple-index"  # The name of the index you want to search

# Create a SearchClient to interact with the specified index
search_client = SearchClient(
    endpoint=endpoint,  # Azure Search endpoint
    index_name=index_name,  # Index name
    credential=AzureKeyCredential(key)  # Authentication using the API key
)

# Perform a search query using the term "product"
results = search_client.search(search_text="product")  # Searches for documents containing the word "product"

# Print the search results
for result in results:
    print(result)  # Outputs each result returned by the search
