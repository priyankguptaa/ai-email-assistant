from pydantic import BaseModel,Field

class EmailResponse(BaseModel):
    subject:str=Field(description="Email subject line")
    body:str=Field(description="Complete email body")
    tone:str=Field(description="Tone of the email")
    
