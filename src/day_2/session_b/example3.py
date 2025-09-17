# Demostarte a text splitting strategy using CharacterTextSplitter

# First, let's load our text file again as we did in the first example
from langchain_community.document_loaders import TextLoader

file_path = "data/story.txt"
loader = TextLoader(file_path)
documents = loader.load()

# Now, import a text splitter. CharacterTextSplitter is a simple and great one to start with.
from langchain.text_splitter import CharacterTextSplitter

# Create an instance of the text splitter
# chunk_size: The maximum size of each chunk (in number of characters).
# chunk_overlap: How many characters to overlap between chunks. This helps maintain context.
# separator: The character used to split the text initially. Default is "\n\n".
text_splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=100,
    chunk_overlap=20
)

# Use the splitter to split the loaded documents
# The result is a new list of smaller Document objects.
split_documents = text_splitter.split_documents(documents)

# Let's see how many chunks we created
print(f"Original document count: {len(documents)}")
print(f"Split document count: {len(split_documents)}")

# Print each of the new, smaller documents
print("\n--- Split Chunks ---")
for i, doc in enumerate(split_documents):
    print(f"Chunk {i+1}:")
    print(f"Content: '{doc.page_content}'")
    print(f"Metadata: {doc.metadata}\n")