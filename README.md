# Task 3 - AI Document Intelligence Pipeline

Upload a PDF or TXT file. The app reads the text, sends it to the Gemini API,
and shows a summary plus extracted details (people, organizations, dates,
amounts, action items).

## Files
- `doc_reader.py` - reads text from PDF and TXT files
- `intelligence.py` - sends the text to Gemini and returns structured JSON
- `app.py` - Streamlit web page
- `sample_docs/sample.txt` - sample offer letter for testing
- `test_*.py`, `list_models.py`, `find_model.py` - small test scripts

## Setup (Windows)
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `.\venv\Scripts\Activate.ps1`
3. Install libraries: `pip install -r ..\requirements.txt`
4. Copy `env-example` to a new file named `.env` and add your Gemini API key.
5. Run the app: `streamlit run app.py`

## Notes
- Scanned (image-only) PDFs are not supported.
- The model name is set in `.env` as `GEMINI_MODEL`.