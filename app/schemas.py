
from pydantic import BaseModel, Field
from typing import List, Optional


# Incoming request
class ProspectRequest(BaseModel):
    query: str = Field(
        ...,
        min_length=3,
        max_length=500,
        description="Natural language prospect discovery query"
    )


# Individual social media or contact link
class SocialLink(BaseModel):
    platform: str
    link: str


# Individual prospect details
class Prospect(BaseModel):
    name: str
    location: Optional[str] = None
    social_link: List[SocialLink] = Field(default_factory=list)


# Final API response
class ProspectResponse(BaseModel):
    success: bool
    query: str
    total_prospects: int
    prospects: List[Prospect] = Field(default_factory=list)
