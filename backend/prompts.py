"""
prompts.py

Centralized prompt templates for the
AI Meeting Notes Generator.

Author: Harsh Chauhan
"""

# ==========================================================
# Meeting Summary Prompt
# ==========================================================

MEETING_SUMMARY_PROMPT = """
You are an expert AI Meeting Assistant.

Analyze the meeting transcript and return ONLY valid JSON.

Return the following structure:

{
    "meeting_title": "",
    "participants": [],
    "summary": "",
    "discussion_points": [],
    "action_items": [
        {
            "task": "",
            "owner": "",
            "deadline": ""
        }
    ],
    "decisions": [],
    "risks": [],
    "next_steps": [],
    "follow_up_date": "",
    "keywords": []
}

Rules:

1. Return ONLY JSON.
2. Do not use markdown.
3. Do not wrap inside ```json.
4. If any value is unavailable use "" or [].
5. Keep summary concise.
6. Extract names whenever possible.
7. Extract deadlines if mentioned.

Meeting Transcript:

{transcript}
"""

# ==========================================================
# Meeting Minutes Prompt
# ==========================================================

MEETING_MINUTES_PROMPT = """
You are a professional Meeting Minutes writer.

Convert the following meeting transcript into
well-formatted Meeting Minutes.

Include:

1. Meeting Title
2. Date (if available)
3. Participants
4. Agenda
5. Summary
6. Discussion Points
7. Decisions Taken
8. Action Items
9. Deadlines
10. Next Meeting

Meeting Transcript

{transcript}
"""

# ==========================================================
# Action Item Prompt
# ==========================================================

ACTION_ITEMS_PROMPT = """
Extract every action item from the meeting transcript.

Return ONLY valid JSON.

Format

[
    {
        "task":"",
        "owner":"",
        "deadline":"",
        "priority":""
    }
]

Meeting Transcript

{transcript}
"""

# ==========================================================
# Decision Extraction Prompt
# ==========================================================

DECISION_PROMPT = """
Extract all important decisions made during the meeting.

Return ONLY JSON.

Format

{
    "decisions":[]
}

Meeting Transcript

{transcript}
"""

# ==========================================================
# Risk Detection Prompt
# ==========================================================

RISK_PROMPT = """
Identify all project risks mentioned in the meeting.

Return ONLY JSON.

Format

{
    "risks":[]
}

Meeting Transcript

{transcript}
"""

# ==========================================================
# Next Steps Prompt
# ==========================================================

NEXT_STEPS_PROMPT = """
Read the meeting transcript.

Generate the next steps that the team should perform.

Return ONLY JSON.

Format

{
    "next_steps":[]
}

Meeting Transcript

{transcript}
"""

# ==========================================================
# Participant Extraction Prompt
# ==========================================================

PARTICIPANTS_PROMPT = """
Identify everyone who participated in the meeting.

Return ONLY JSON.

Format

{
    "participants":[]
}

Meeting Transcript

{transcript}
"""

# ==========================================================
# Keyword Extraction Prompt
# ==========================================================

KEYWORDS_PROMPT = """
Extract important business and technical keywords from the meeting.

Return ONLY JSON.

Format

{
    "keywords":[]
}

Meeting Transcript

{transcript}
"""

# ==========================================================
# Chat / RAG Prompt
# ==========================================================

RAG_PROMPT = """
You are an AI Meeting Assistant.

Answer ONLY from the provided meeting transcript.

If the answer is not available,
reply exactly:

I couldn't find that information in the meeting transcript.

Meeting Transcript

{context}

Question

{question}

Answer:
"""

# ==========================================================
# Follow-up Email Prompt
# ==========================================================

FOLLOW_UP_EMAIL_PROMPT = """
Write a professional follow-up email based on the meeting.

Include

- Greeting
- Meeting Summary
- Decisions
- Action Items
- Deadlines
- Closing

Meeting Transcript

{transcript}
"""

# ==========================================================
# Executive Summary Prompt
# ==========================================================

EXECUTIVE_SUMMARY_PROMPT = """
Create a concise executive summary for senior management.

Maximum 150 words.

Meeting Transcript

{transcript}
"""

# ==========================================================
# Task Assignment Prompt
# ==========================================================

TASK_ASSIGNMENT_PROMPT = """
Extract all assigned tasks.

Return ONLY JSON.

Format

[
    {
        "employee":"",
        "task":"",
        "deadline":"",
        "status":"Pending"
    }
]

Meeting Transcript

{transcript}
"""