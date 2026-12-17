from fastapi import FastAPI
from backend.email_chain import structured_generate_chain,rewrite_chain,summary_chain
from backend.schemas.api_schemas import GenerateEmailRequest,SummarizeEmailRequest,RewriteEmailRequest

app = FastAPI(title="AI Email Assistant")

@app.get("/")
def home():
    return{"message":"AI Email Assistant is running"}

@app.post("/generate")
def generate_email(request:GenerateEmailRequest):
    result = structured_generate_chain.invoke({
        "instruction":request.instruction,
        "tone":request.tone
    })
    return result.model_dump()

@app.post("/rewrite")
def rewrite_email(request:RewriteEmailRequest):
    result = rewrite_chain.invoke({
        "tone":request.tone,
        "email":request.email
    })
    return {"rewritten_email":result}


@app.post("/summarize")
def summarize_email(request:SummarizeEmailRequest):
    result = summary_chain.invoke({
        "email":request.email
    })
    return {"summary":result}
    