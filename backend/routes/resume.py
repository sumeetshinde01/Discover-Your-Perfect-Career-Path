"""
Resume Analyser Route: /analyse-resume
Accepts PDF upload → extracts text → sends to Gemini AI → returns structured analysis
"""
import os
import json
import tempfile

import fitz  # PyMuPDF
import google.generativeai as genai
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from db import get_db_connection, rows_to_dicts

resume_bp = Blueprint('resume', __name__)

# API config handled inside function

# Careers in DB for mapping
CAREER_NAMES = [
    "Software Engineer", "Data Scientist", "Medical Doctor", "Mechanical Engineer",
    "Biotechnologist", "Chartered Accountant", "Investment Banker", "Marketing Manager",
    "Business Analyst", "HR Manager", "UX/UI Designer", "Journalist",
    "Lawyer", "Psychologist", "Content Creator"
]


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Extract all text from PDF bytes using PyMuPDF."""
    text = ""
    with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text.strip()


def analyse_with_gemini(resume_text: str) -> dict:
    """
    Send resume text to Gemini and get structured JSON analysis back.
    Returns a dict with: extracted_skills, skill_gaps, matched_careers, summary, advice.
    """
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in .env")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-flash-latest")

    career_list = ", ".join(CAREER_NAMES)

    prompt = f"""
You are an expert career counselor and HR professional. Analyse the following resume text and return a structured JSON response.

RESUME TEXT:
\"\"\"
{resume_text[:6000]}
\"\"\"

AVAILABLE CAREER PATHS (choose from this list for matching):
{career_list}

Respond ONLY with a valid JSON object (no markdown, no explanation) in exactly this format:
{{
  "candidate_name": "Full name extracted from resume or 'Unknown'",
  "education": "Latest qualification and institution",
  "years_experience": "Estimated years of experience as a number string e.g. '3'",
  "extracted_skills": [
    {{ "skill": "skill name", "level": "Beginner|Intermediate|Advanced", "category": "Technical|Soft Skills|Domain" }}
  ],
  "skill_gaps": [
    {{ "skill": "missing skill name", "importance": "High|Medium|Low", "reason": "why this skill matters for their target path" }}
  ],
  "matched_careers": [
    {{ "career": "career name from the list", "match_score": 85, "reason": "brief reason" }}
  ],
  "strengths": ["strength 1", "strength 2", "strength 3"],
  "improvement_areas": ["area 1", "area 2"],
  "overall_summary": "2-3 sentence professional assessment of the candidate",
  "next_steps": ["actionable step 1", "actionable step 2", "actionable step 3"]
}}

Rules:
- matched_careers: pick 3-5 best matches from the provided list, match_score must be 0-100
- extracted_skills: list 6-12 skills found in the resume
- skill_gaps: list 4-6 important missing skills based on the matched careers
- Be specific and professional in all fields
"""

    response = model.generate_content(prompt)
    raw = response.text.strip()

    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    return json.loads(raw)


@resume_bp.route('/analyse-resume', methods=['POST'])
@jwt_required()
def analyse_resume():
    """
    Accept a PDF file upload, extract text, send to Gemini AI,
    return structured career analysis.
    """
    if 'resume' not in request.files:
        return jsonify({'error': 'No file uploaded. Please upload a PDF file.'}), 400

    file = request.files['resume']

    if file.filename == '':
        return jsonify({'error': 'No file selected.'}), 400

    if not file.filename.lower().endswith('.pdf'):
        return jsonify({'error': 'Only PDF files are supported.'}), 400

    # Read file bytes (limit to 5MB)
    pdf_bytes = file.read()
    if len(pdf_bytes) > 5 * 1024 * 1024:
        return jsonify({'error': 'File too large. Maximum size is 5MB.'}), 400

    # Extract text
    try:
        resume_text = extract_text_from_pdf(pdf_bytes)
    except Exception as e:
        return jsonify({'error': f'Failed to read PDF: {str(e)}'}), 400

    if len(resume_text) < 50:
        return jsonify({'error': 'Could not extract enough text from the PDF. Please ensure it is not a scanned image-only PDF.'}), 400

    # Analyse with Gemini
    try:
        analysis = analyse_with_gemini(resume_text)
    except ValueError as e:
        return jsonify({'error': str(e)}), 503
    except json.JSONDecodeError:
        return jsonify({'error': 'AI returned an unexpected format. Please try again.'}), 500
    except Exception as e:
        return jsonify({'error': f'AI analysis failed: {str(e)}'}), 500

    return jsonify({
        'success': True,
        'analysis': analysis,
        'characters_analysed': len(resume_text)
    })
