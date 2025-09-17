# load a PDF file and convert each page into a Document object

# Import the specific loader for PDF files
from langchain_community.document_loaders import PyPDFLoader

# Define the path to our PDF file
pdf_path = "data/sample.pdf"

# Create an instance of the PyPDFLoader
loader = PyPDFLoader(pdf_path)

# Load the PDF. This loader creates one Document per page in the PDF.
# The result is a list of Document objects, one for each page.
pages_as_documents = loader.load()

# Let's check how many pages (documents) were loaded
print(f"Loaded {len(pages_as_documents)} pages from the PDF.")

# Print the metadata of the first page to see the difference
print("\n--- Metadata of Page 1 ---")
print(pages_as_documents[0].metadata)

# Print the first 150 characters of the first page's content
print("\n--- Content of Page 1 (first 150 chars) ---")
print(pages_as_documents[0].page_content[:150])