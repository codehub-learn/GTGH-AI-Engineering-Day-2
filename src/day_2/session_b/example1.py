# Load a simple text file and convert it into Document objects.

# Import the specific loader for text files from the langchain_community library
from langchain_community.document_loaders import TextLoader

# Define the path to our text file
file_path = "data/story.txt"

# Create an instance of the TextLoader with the file path
loader = TextLoader(file_path)

# Call the load() method to read the file and create Document objects
# The result is a list of Documents. For a simple text file, it's usually one Document.
documents = loader.load()

# Print the content of the first document in the list
print("--- Document Content ---")
print(documents[0].page_content)
print("\n--- Document Metadata ---")
print(documents[0].metadata)

# Let's see the type of the 'documents' object
print(f"\nType of 'documents': {type(documents)}")
# And the type of a single item inside the list
print(f"Type of an item in the list: {type(documents[0])}")