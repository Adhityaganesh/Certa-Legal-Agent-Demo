import json
from langchain.tools import tool

DOCUMENT_STORE = []


def set_llm(llm_instance):
    global _llm
    _llm = llm_instance


def _call_llm(prompt: str) -> str:
    response = _llm.invoke(prompt)
    return response.content


@tool
def classify_document(document_text: str) -> str:
    """
    Classifies what type of Indian legal document this is.
    Returns document type, governing law, and parties involved.
    Input: raw text of the document.
    """
    prompt = f"""Classify this Indian legal document. Return ONLY valid JSON:
{{
  "document_type": "<NDA/Employment Contract/Vakalatnama/Lease Agreement/Arbitration Agreement/Legal Notice/Case Tracker/Other>",
  "governing_law": "<specific Indian act>",
  "parties": {{"party_1": "<name or null>", "party_2": "<name or null>"}},
  "document_date": "<DD-MM-YYYY or null>",
  "confidence": "HIGH/MEDIUM/LOW",
  "classification_reason": "<one sentence>"
}}

DOCUMENT:
{document_text[:1500]}"""
    return _call_llm(prompt)


@tool
def extract_fields(document_text: str, document_type: str) -> str:
    """
    Extracts structured key fields and clauses from an Indian legal document.
    Input: document text and its classified type.
    """
    prompt = f"""Extract key fields from this {document_type}. Return ONLY valid JSON:
{{
  "key_fields": {{
    "effective_date": "<date or null>",
    "expiry_date": "<date or null>",
    "governing_jurisdiction": "<court or city or null>",
    "consideration_amount": "<INR amount or null>",
    "notice_period": "<e.g. 30 days or null>",
    "confidentiality_period": "<duration or null>",
    "stamp_duty_paid": "YES/NO/NOT MENTIONED",
    "notarised": "YES/NO/NOT MENTIONED"
  }},
  "key_clauses": {{
    "arbitration_clause": "<present/absent + AC Act 1996 reference yes/no>",
    "termination_clause": "<present/absent>",
    "non_compete_clause": "<present/absent>",
    "force_majeure_clause": "<present/absent>",
    "indemnity_clause": "<present/absent>"
  }},
  "indian_acts_referenced": ["<list>"],
  "pan_aadhaar_exposed": "YES/NO"
}}

DOCUMENT:
{document_text[:1500]}"""
    return _call_llm(prompt)


@tool
def flag_issues(document_text: str, document_type: str, extracted_fields: str) -> str:
    """
    Flags risks, missing clauses, and deadlines specific to Indian law.
    Input: document text, type, and extracted fields JSON string.
    """
    prompt = f"""Review this {document_type} and flag issues for Indian law compliance.
Return ONLY valid JSON:
{{
  "total_flags": <number>,
  "flags": [
    {{
      "flag_id": 1,
      "severity": "CRITICAL/HIGH/MEDIUM/LOW",
      "category": "MISSING_CLAUSE/RISK/DEADLINE/ANOMALY/COMPLIANCE",
      "description": "<what is wrong>",
      "indian_law_reference": "<relevant Indian act or null>",
      "recommended_action": "<what reviewer should do>"
    }}
  ],
  "upcoming_deadlines": [
    {{
      "description": "<what is due>",
      "date": "<DD-MM-YYYY or null>",
      "urgency": "URGENT/NORMAL"
    }}
  ]
}}

EXTRACTED FIELDS:
{extracted_fields[:500]}

DOCUMENT:
{document_text[:1000]}"""
    return _call_llm(prompt)


@tool
def detect_cross_document_conflicts(new_document_summary: str, new_document_type: str) -> str:
    """
    Compares current document against all previously processed documents to detect conflicts.
    Input: summary of new document and its type.
    """
    if not DOCUMENT_STORE:
        return json.dumps({
            "conflicts_found": 0,
            "conflicts": [],
            "note": "First document — no prior documents to compare."
        })

    prior = json.dumps(DOCUMENT_STORE, indent=1)

    prompt = f"""Compare this NEW {new_document_type} against prior documents.
Find conflicts, contradictions, or inconsistencies between them.
Return ONLY valid JSON:
{{
  "conflicts_found": <number>,
  "conflicts": [
    {{
      "conflict_id": 1,
      "severity": "CRITICAL/HIGH/MEDIUM",
      "between_documents": ["<doc 1>", "<doc 2>"],
      "conflict_description": "<what conflicts>",
      "indian_law_implication": "<legal consequence>",
      "recommended_action": "<what lawyer must do>"
    }}
  ]
}}

NEW DOCUMENT ({new_document_type}):
{new_document_summary[:600]}

PRIOR DOCUMENTS:
{prior[:800]}"""
    return _call_llm(prompt)


@tool
def route_document(document_type: str, flags_json: str) -> str:
    """
    Decides which stakeholder this document should be routed to.
    Input: document type and flags JSON from flag_issues tool.
    """
    prompt = f"""Decide routing for this {document_type} based on flags.
Routing rules:
- No flags → Law Intern
- 1-2 flags or MEDIUM → Junior Associate
- 3+ flags or HIGH → Senior Associate
- CRITICAL or deadline within 7 days → Partner

Return ONLY valid JSON:
{{
  "route_to": "Law Intern / Junior Associate / Senior Associate / Partner",
  "urgency": "LOW/MEDIUM/HIGH/CRITICAL",
  "justification": "<specific reason referencing actual flags>",
  "action_required": "<exact action the routed person must take>",
  "escalation_trigger": "<condition for further escalation or null>"
}}

FLAGS:
{flags_json[:600]}"""
    return _call_llm(prompt)


def get_tools():
    return [
        classify_document,
        extract_fields,
        flag_issues,
        detect_cross_document_conflicts,
        route_document,
    ]


def analyse_document(document_text: str, file_name: str) -> dict:
    """Single LLM call: classify + extract + flag + route."""
    import re
    # Detect spreadsheet/tracker files by filename
    is_spreadsheet = file_name.lower().endswith((".xlsx", ".csv", ".xls"))

    if is_spreadsheet:
        prompt = f"""Indian legal analyst. This is a spreadsheet/case tracker file from a law firm.
Analyse it as an internal case management document, NOT a legal contract.
Return ONLY this JSON, no other text:
{{"document_type":"Case Tracker","parties":{{"party_1":null,"party_2":null}},"summary":"<2 sentences describing the cases tracked, any overdue matters, and urgent upcoming hearings>","key_fields":{{"effective_date":null,"expiry_date":null,"governing_jurisdiction":null,"consideration_amount":null,"notice_period":null,"stamp_duty_paid":"NOT MENTIONED","notarised":"NOT MENTIONED"}},"key_clauses":{{"arbitration_clause":null,"termination_clause":null,"non_compete_clause":null,"force_majeure_clause":null,"confidentiality_clause":null}},"flags":[{{"severity":"CRITICAL/HIGH/MEDIUM/LOW","category":"DEADLINE/RISK/ANOMALY","description":"<issue e.g. overdue matter or imminent hearing>","law_reference":null,"recommended_action":"<action>"}}],"routing":{{"route_to":"Law Intern/Junior Associate/Senior Associate/Partner","urgency":"LOW/MEDIUM/HIGH/CRITICAL","justification":"<why>","action_required":"<next step>"}}}}

Flag OVERDUE matters as CRITICAL. Flag hearings within 7 days as HIGH.
Route: no urgent matters→Intern, upcoming hearings→Junior, OVERDUE matters→Partner.

SPREADSHEET CONTENT ({file_name}):
{document_text[:1800]}"""
    else:
        prompt = f"""Indian legal analyst. Return ONLY this JSON, no other text:
{{"document_type":"<NDA/Employment Contract/Lease Agreement/Vakalatnama/Legal Notice/Arbitration Agreement/Other>","parties":{{"party_1":"<or null>","party_2":"<or null>"}},"summary":"<2 sentences: what this document is, who the parties are, and the single biggest risk>","key_fields":{{"effective_date":"<or null>","expiry_date":"<or null>","governing_jurisdiction":"<or null>","consideration_amount":"<or null>","notice_period":"<or null>","stamp_duty_paid":"YES/NO/NOT MENTIONED","notarised":"YES/NO/NOT MENTIONED"}},"key_clauses":{{"arbitration_clause":"<text or null>","termination_clause":"<text or null>","non_compete_clause":"<text or null>","force_majeure_clause":"<text or null>","confidentiality_clause":"<text or null>"}},"flags":[{{"severity":"CRITICAL/HIGH/MEDIUM/LOW","category":"MISSING_CLAUSE/RISK/DEADLINE/COMPLIANCE","description":"<issue>","law_reference":"<Act or null>","recommended_action":"<action>"}}],"routing":{{"route_to":"Law Intern/Junior Associate/Senior Associate/Partner","urgency":"LOW/MEDIUM/HIGH/CRITICAL","justification":"<why>","action_required":"<next step>"}}}}

Route: no flags→Intern, MEDIUM→Junior, HIGH/3+flags→Senior, CRITICAL→Partner.

DOCUMENT ({file_name}):
{document_text[:1800]}"""

    raw = _call_llm(prompt).strip()
    match = re.search(r'```(?:json)?\s*(\{[\s\S]*\})\s*```', raw)
    if match:
        raw = match.group(1)
    start = raw.find('{')
    if start != -1:
        depth = 0
        for i, ch in enumerate(raw[start:], start):
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(raw[start:i+1])
                    except Exception:
                        break
    return {"error": "Could not parse JSON", "raw": raw[:300]}