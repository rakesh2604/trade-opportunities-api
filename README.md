# Trade Opportunities API

A FastAPI service that analyzes market data and provides trade opportunity insights for specific sectors in India using DuckDuckGo Search and Google Gemini API.

## Features

*   **Market Analysis**: Automates gathering of sector-specific news and trends.
*   **AI Insights**: Uses Google Gemini to generate structured trade opportunity reports.
    *   **Multi-Model Strategy**: Tries `gemini-2.0-flash`, `gemini-flash-latest`, and `gemini-pro-latest` in order for maximum reliability.
    *   **Clean Output**: Returns raw Markdown ready for rendering.
*   **Security**: Implements API Key authentication and Rate Limiting (5 req/min).

## Setup

1.  **Clone the repository**
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Environment Variables**:
    Create a `.env` file in the root directory:
    ```
    GEMINI_API_KEY=your_gemini_api_key_here
    ```
    *(For testing, you might need to export this variable in your shell if not using .env file directly)*

4.  **Run the application**:
    ```bash
    uvicorn app.main:app --reload
    ```

## API Usage

### Endpoint: `GET /api/v1/analyze/{sector}`

**Headers**:
*   `X-API-Key`: `secret-token-123` (Default dev key)

**Example Request**:
```bash
curl -X 'GET' \
  'http://127.0.0.1:8000/api/v1/analyze/pharmaceuticals' \
  -H 'accept: application/json' \
  -H 'X-API-Key: secret-token-123'
```

**Response**:
Returns a JSON object containing the markdown report.

## Deployment (Render)

This repository is ready for deployment on [Render](https://render.com).

1.  **Push to GitHub/GitLab**.
2.  **Create a New Web Service** on Render.
3.  **Connect your repository**.
4.  **Configuration**:
    *   **Runtime**: Python 3
    *   **Build Command**: `pip install -r requirements.txt`
    *   **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
        *   *Note: If Render defaults to `gunicorn app:app`, change it to the command above!*
    *   **Environment Variables**: Add `GEMINI_API_KEY` with your actual key.
5.  **Blueprint**: Alternatively, use the included `render.yaml` ("Blueprints" tab).
