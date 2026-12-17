from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.schemas.email_schema import EmailResponse

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

parser = StrOutputParser()



generate_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a professional email writing assistant.

    Generate exactly one complete email.

    Follow these formatting rules:
    1. Write the greeting on its own line.
    2. Leave one blank line after the greeting.
    3. Keep each paragraph separate.
    4. Leave one blank line between paragraphs.
    5. Put the closing on its own line.
    6. Put the sender's name and contact placeholders on separate lines.
    7. Never combine the entire email into one paragraph.

    Do not invent facts or commitments that the user hasn't provided.
    Do not assume leave is paid or unpaid.
    Use placeholders for essential missing information.
    """),
    ("human", "Write a {tone} email about: {instruction}")
])


structured_llm = llm.with_structured_output(EmailResponse)
structured_generate_chain = generate_prompt | structured_llm



rewrite_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an expert email editor.
    Rewrite the email exactly once.
    Do not provide alternatives or explanations.
    """),
    ("human", "Rewrite this email in a {tone} tone:\n\n{email}")
])

rewrite_chain = rewrite_prompt | llm | parser



summary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an email summarization assistant."),
    ("human", "Summarize this email briefly:\n\n{email}")
])

summary_chain = summary_prompt | llm | parser
