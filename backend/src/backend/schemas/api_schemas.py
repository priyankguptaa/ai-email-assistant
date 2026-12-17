from pydantic import BaseModel, Field


class GenerateEmailRequest(BaseModel):
    instruction: str = Field(description="What email should be written")
    tone: str = Field(default="professional")


class RewriteEmailRequest(BaseModel):
    email: str = Field(description="Original email content")
    tone: str = Field(default="professional")


class SummarizeEmailRequest(BaseModel):
    email: str = Field(description="Email content to summarize")
