# Intorduction to prompt templates and chaining
# with LCEL (|) operator

import os
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

# 1. Instantiate the client for the chat model
model = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

# 2. Create a Prompt Template
# {topic} is a variable that will be dynamically replaced.
prompt_template = ChatPromptTemplate.from_template(
    "Tell me an interesting fact about the following topic: {topic}"
)

# 3. Build the chain using LCEL (|)
# The flow is: input -> prompt_template -> model -> output
chain = prompt_template | model

# 4. Invoke the chain with a specific value for the 'topic'
topic_input = "Space"
response = chain.invoke({"topic": topic_input}) # The input is a dictionary

# 5. Print the response
# The response is an AIMessage object, so we access its content.
print("Topic: ", topic_input)
print("Model's Response:")
print(response.content)