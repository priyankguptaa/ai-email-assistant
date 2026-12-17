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
    Generate exactly one email.
    Do not invent facts or commitments that the user hasn't provided.
    Do not assume leave is paid or unpaid.
    Use placeholders only for essential missing information.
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
