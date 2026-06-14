# Legal Document Analysis Agent

An AI agent that analyses Indian legal documents — classifies them, extracts structured data, flags risks under Indian law, and routes to the right stakeholder.

## What it does

1. **Classifies** the document type (NDA, Lease Agreement, Vakalatnama, Arbitration Agreement, Employment Contract, Legal Notice, Case Tracker)
2. **Extracts** structured key fields and clauses (parties, dates, amounts, arbitration clause, termination clause, etc.)
3. **Flags** risks, missing clauses, and deadlines with severity levels (CRITICAL / HIGH / MEDIUM / LOW) and Indian statute references
4. **Routes** to the right person — Law Intern, Junior Associate, Senior Associate, or Partner — with a specific action required

## Supported formats

PDF · DOCX · TXT · PPTX · XLSX

## Stack

- **LLM:** Llama 3.3 70B via [Groq](https://groq.com) (free tier)
- **Framework:** LangChain + LangGraph
- **UI:** Streamlit
- **Document loading:** pdfplumber, python-docx, python-pptx, openpyxl

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file:
```
GROQ_API_KEY=your_key_here
```

Run the app:
```bash
streamlit run app.py
```

Get a free Groq API key at [console.groq.com](https://console.groq.com).

## Sample documents

7 sample Indian legal documents are included in `sample_documents/` covering all supported types and formats.
