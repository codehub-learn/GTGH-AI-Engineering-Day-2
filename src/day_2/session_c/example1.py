# Creating Your First Embeddings with Azure OpenAI

# main_v1.py

# Import the required library from OpenAI
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

# --- Configuration ---
load_dotenv()  # Load environment variables from a .env file if present

# Initialize the AzureOpenAI client
# The client will automatically use the environment variables for configuration
client = AzureOpenAI(
    api_version="2025-09-01",
    azure_deployment="text-embedding-3-small"
)

# --- Embedding Generation ---

# The text we want to convert into an embedding
text_to_embed = "The sun is a star."

# Call the embeddings create method
# - model: Specifies the deployment name of the embedding model.
# - input: The text to be embedded.
embedding_response = client.embeddings.create(
    model=os.environ["AZURE_OPENAI_EMBEDDING_DEPLOYMENT"], 
    input=text_to_embed
)

# Extract the embedding vector from the response
# The response contains a list of embedding objects; we take the first one.
embedding_vector = embedding_response.data[0].embedding

# Print the results
print(f"Original Text: '{text_to_embed}'")
print("-" * 50)
# An embedding is just a long list of numbers (a vector)
print(f"Embedding Vector (first 5 numbers): {embedding_vector[:5]}") 
print("-" * 50)
print(f"Vector Dimensions: {len(embedding_vector)}")