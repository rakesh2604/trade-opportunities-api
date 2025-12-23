from fastapi import APIRouter, Depends, HTTPException, Request, Query, Response
from fastapi.responses import StreamingResponse
from app.services.data_collection import get_market_data
from app.services.analysis import analyze_sector
from app.services.pdf_generator import generate_pdf_report
from app.middleware.security import limiter, get_api_key
from app.models.schemas import MarketAnalysisResponse
from io import BytesIO

router = APIRouter()

import json

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_market(
    request: Request,
    sector: str,
    format: str = Query("json_view", enum=["json_view", "json_download", "pdf"], description="view: Return JSON body, download: JSON file, pdf: PDF file"),
    api_key: str = Depends(get_api_key)
):
    """
    Analyzes the specific sector.
    
    Options:
    * `json_view` (default): View results in API
    * `json_download`: Download .json file
    * `pdf`: Download .pdf file
    """
    if not sector:
        raise HTTPException(status_code=400, detail="Sector name is required")

    # 1. Collect Data
    market_data = get_market_data(sector)
    
    # 2. Analyze with AI
    report = analyze_sector(sector, market_data)
    
    # PDF Download
    if format == "pdf":
        pdf_bytes = generate_pdf_report(sector, report)
        if not pdf_bytes:
             raise HTTPException(status_code=500, detail="Failed to generate PDF")
             
        return StreamingResponse(
            BytesIO(pdf_bytes), 
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={sector}_report.pdf"}
        )

    # Response Object
    response_data = MarketAnalysisResponse(sector=sector, report=report)

    # JSON Download
    if format == "json_download":
        json_str = response_data.model_dump_json(indent=2)
        return StreamingResponse(
            BytesIO(json_str.encode('utf-8')),
            media_type="application/json",
            headers={"Content-Disposition": f"attachment; filename={sector}_report.json"}
        )

    # Default: JSON View
    return response_data
