from fastapi.testclient import TestClient
from app.main import app
import os
from unittest.mock import patch

client = TestClient(app)

# Mock environment if needed, but we are running against the loaded app
# We need to make sure the API Key matches what is in security.py
API_KEY = "secret-token-123"

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Trade Opportunities API is running. Access docs at /docs"}

def test_auth_failure():
    response = client.get("/api/v1/analyze/tech")
    assert response.status_code == 403

def test_analyze_sector_json_view():
    # We mock the heavy services to avoid hitting real APIs during standard testing
    # strict unit testing would mock data_collection and analysis.
    # For this task, we will allow integration calls OR mock them. 
    # Let's mock them to ensure tests are stable and fast.
    
    with patch("app.api.market_routes.get_market_data") as mock_data, \
         patch("app.api.market_routes.analyze_sector") as mock_analysis:
        
        mock_data.return_value = "Mocked Search Data"
        mock_analysis.return_value = "**Mocked Markdown Report**"
        
        headers = {"X-API-Key": API_KEY}
        response = client.get("/api/v1/analyze/technology?format=json_view", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["sector"] == "technology"
        assert data["report"] == "**Mocked Markdown Report**"

def test_analyze_sector_pdf_download():
    with patch("app.api.market_routes.get_market_data") as mock_data, \
         patch("app.api.market_routes.analyze_sector") as mock_analysis, \
         patch("app.api.market_routes.generate_pdf_report") as mock_pdf:
        
        mock_data.return_value = "Mocked Data"
        mock_analysis.return_value = "Report"
        mock_pdf.return_value = b"%PDF-Mock"
        
        headers = {"X-API-Key": API_KEY}
        response = client.get("/api/v1/analyze/technology?format=pdf", headers=headers)
        
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/pdf"
        assert response.content == b"%PDF-Mock"

if __name__ == "__main__":
    try:
        test_read_main()
        test_auth_failure()
        test_analyze_sector_json_view()
        test_analyze_sector_pdf_download()
        print("All tests passed!")
    except Exception as e:
        print(f"Test failed: {e}")
        exit(1)
