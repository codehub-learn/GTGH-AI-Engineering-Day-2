# This is the same as example1.py but uses environment variables to store sensitive information.

import os
from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv


load_dotenv(".env.loc")  # Load environment variables from a .env file

# 1. Instantiate a chat model (client)
model = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

# 2. Invoke the model with a simple prompt 
question = "Who are you?."
response = model.invoke(question)

# 3. Print the response
print("Question: ", question)
print("Model's Response:")
print(response.content)
# print(response) # Uncomment to see the full response object
