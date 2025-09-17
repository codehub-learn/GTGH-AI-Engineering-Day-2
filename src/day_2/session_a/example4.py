# Intorduction to output parsers

import os
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import CommaSeparatedListOutputParser
from dotenv import load_dotenv

load_dotenv()

# 1. Create the Output Parser
# This parser expects a comma-separated string and converts it into a Python list.
output_parser = CommaSeparatedListOutputParser()

# 2. Create the Prompt Template with formatting instructions
# {format_instructions} is a special variable where the parser injects its guidelines.
prompt_template = ChatPromptTemplate.from_template(
    "Generate a list of 3 specific examples for the following topic: {topic}.\n{format_instructions}"
)

# 3. Instantiate the client for the chat model
model = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

# 4. Chain all the components together using LCEL
chain = prompt_template | model | output_parser

# 5. Invoke the chain
topic_input = "Programming Languages"
response = chain.invoke({
    "topic": topic_input,
    "format_instructions": output_parser.get_format_instructions() # We get the instructions from the parser
})

# 6. Print the response
# The response is no longer a string, but a list!
print("Topic: ", topic_input)
print("Type of response: ", type(response))
print("Model's response (as a list):", response)

# We can now process the response like any other list
for item in response:
    print(f"- {item.strip()}")