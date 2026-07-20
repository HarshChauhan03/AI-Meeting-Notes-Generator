"""
summarizer.py

AI Meeting Notes Generator

Features
--------
- Meeting Summary
- Key Discussion Points
- Action Items
- Decisions
- Deadlines
- Participants
- Next Meeting Suggestions

Author: Harsh Chauhan
"""

from prompts import MEETING_SUMMARY_PROMPT
from langchain_core.prompts import PromptTemplate

self.prompt = PromptTemplate.from_template(
    MEETING_SUMMARY_PROMPT
)

logger = logging.getLogger(__name__)

class MeetingSummarizer:
    """
    Meeting transcript summarizer using Google Gemini.
    """

    def __init__(self):

        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.2,
            convert_system_message_to_human=True,
        )

        self.prompt = PromptTemplate.from_template(
            """
You are an expert Meeting Minutes Assistant.

Your task is to analyze the meeting transcript and return ONLY valid JSON.

Return the response in this format.

{{
    "meeting_title":"",
    "participants":[],
    "summary":"",
    "discussion_points":[],
    "action_items":[
        {{
            "task":"",
            "owner":"",
            "deadline":""
        }}
    ],
    "decisions":[],
    "risks":[],
    "next_steps":[],
    "follow_up_date":"",
    "keywords":[]
}}

Rules:

1. Do NOT return markdown.
2. Do NOT use ```json
3. Output ONLY JSON.
4. If information is unavailable, use "" or [].
5. Keep summary under 200 words.

Meeting Transcript

{transcript}

"""
        )

    def summarize(self, transcript: str) -> Dict[str, Any]:
        """
        Generate structured meeting notes.
        """

        try:

            chain = self.prompt | self.llm

            response = chain.invoke(
                {
                    "transcript": transcript
                }
            )

            result = response.content.strip()

            parsed = json.loads(result)

            logger.info("Meeting summarized successfully.")

            return parsed

        except Exception as e:

            logger.exception("Meeting summarization failed.")

            raise Exception(
                f"Meeting summarization failed: {str(e)}"
            )


def generate_meeting_summary(
    transcript: str,
) -> Dict[str, Any]:
    """
    Helper function.

    Parameters
    ----------
    transcript : str

    Returns
    -------
    dict
    """

    summarizer = MeetingSummarizer()

    return summarizer.summarize(transcript)