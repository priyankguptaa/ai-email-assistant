import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

prompt = ChatPromptTemplate.from_template(
    """
    Write a professional email based on the following instruction:
    {instruction}
    Return only the mail content
    """
)

parser = StrOutputParser()

email_chain = prompt | llm | parser

def generate_email(instruction:str):
    return email_chain.invoke({
        "instruction":instruction
    })

if __name__ == "__main__" :
    result = generate_email("write a email requesting my manager one day leave")
    print("\n Generated email\n")
    print(result)