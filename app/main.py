
from fastapi import FastAPI, HTTPException
from pydantic import ValidationError

from app.schemas import ProspectRequest, ProspectResponse
from app.config import settings
from app.services.discovery_service import discover

app = FastAPI(
    title=settings.app_name,
    description="AI-powered multi-platform prospect discovery system",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {
        "success": True,
        "message": "AI Prospect Discovery API is running!"
    }


@app.get("/health")
async def health_check():
    return {
        "success": True,
        "status": "healthy"
    }


@app.post(
    "/prospect-discovery",
    response_model=ProspectResponse
)
async def discover_prospects(request: ProspectRequest):
    try:
        prospects = await discover(request.query)

        return ProspectResponse(
            success=True,
            query=request.query,
            total_prospects=len(prospects),
            prospects=prospects
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except ValidationError as error:
        raise HTTPException(
            status_code=422,
            detail="Invalid prospect data returned"
        )

    except Exception as error:
        print(f"Prospect discovery error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Prospect discovery failed. Please try again later."
        )
