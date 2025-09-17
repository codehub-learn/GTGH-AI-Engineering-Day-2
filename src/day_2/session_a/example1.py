# This example demonstrates how to use the AzureOpenAI class from langchain_openai
# to interact with a completion model deployed on Azure OpenAI Service.

# Import the AzureChatOpenAI class from LangChain's OpenAI module
from langchain_openai import AzureChatOpenAI

# Initialize the AzureChatOpenAI model with local configuration
model = AzureChatOpenAI(
    # The endpoint for your Azure OpenAI service (in this case, a local server)
    azure_endpoint="http://localhost:4000",
    # Your API key for authentication (stored securely, e.g., in docker/config.yaml)
    api_key="my-secret-key",
    # The name of the deployment you want to use (e.g., GPT-4 Turbo)
    azure_deployment="gpt-4-turbo",
    # The API version to use for the request (should match your Azure setup)
    api_version="2025-09-01",
)

# Define the input question to send to the model
question = "Who are you?"

# Send the question to the model and get the response
response = model.invoke(question)

# Print the original question
print("Question: ", question)

# Print only the content of the model's response
print("Model's Response:")
print(response.content)

# Uncomment the line below to see the full response object, including metadata
# print(response)
