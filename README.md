# Log Analyzer API

**Description**  
A Python API that analyzes log files, classifies events as INFO, WARNING, or ERROR, and identifies the most frequent errors. Returns structured JSON for easy integration with other tools or dashboards.

**Technologies**  
- Python 3  
- FastAPI  
- JSON

**Features**  
- Upload log files via API  
- Analyze and count INFO, WARNING, and ERROR events  
- Identify top 5 most frequent errors  
- Returns structured JSON results for automation and reporting

**Getting Started**  
Activate the virtual environment with `source venv/bin/activate`, install dependencies with `pip install -r requirements.txt`, and run the API with `python -m uvicorn app.main:app --reload`. Open your browser and navigate to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs), then upload a `.log` file to the `/analyze` endpoint to see the JSON response.

**Example JSON Output**

```json
{
  "total_lines": 6,
  "info_count": 2,
  "warning_count": 1,
  "error_count": 3,
  "top_errors": {
    "ERROR Database connection failed": 2,
    "ERROR Timeout occurred": 1
  }
}
