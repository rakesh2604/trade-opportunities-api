from pydantic import BaseModel

class MarketAnalysisResponse(BaseModel):
    sector: str
    report: str
