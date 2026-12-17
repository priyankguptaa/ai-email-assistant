import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

parser = StrOutputParser()

generate_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an email writing assistant.

        Rules:
        1. Generate exactly ONE email.
        2. Never provide options, alternatives, or multiple versions.
        3. Do not explain your response.
        4. Include only one subject and one email body.
        5. Use placeholders when information is missing.
        """
    ),
    (
        "human",
        """
        Write a {tone} email based on this instruction:

        {instruction}
        """
    )
])

generate_chain = generate_prompt | llm | parser

rewrite_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert email editor.
        Rewrite the email exactly once.
        Do not provide alternatives or explanations.
        """
    ),
    (
        "human",
        "Rewrite this email in a {tone} tone:\n\n{email}"
    )
])

rewrite_chain = rewrite_prompt | llm | parser

summary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an email summarization assistant."),
    ("human", "Summarize this email briefly:\n\n{email}")
])

summary_chain = summary_prompt | llm |parser


if __name__ == "__main__" :
    result = generate_chain.invoke({
        "tone": "professional",
        "instruction": "Request one day of leave from my manager."
    })
    print("\ngenerated email\n",result)

    rewritten = rewrite_chain.invoke({
        "tone": "friendly",
        "email": "I need leave tomorrow. Please approve it."
    })

    print("\nREWRITTEN EMAIL:\n", rewritten)

    summary = summary_chain.invoke({
        "email": "Dear Team, our project deadline has been moved to Friday. Please complete your assigned tasks and submit updates by Thursday evening."
    })

    print("\nEMAIL SUMMARY:\n", summary)