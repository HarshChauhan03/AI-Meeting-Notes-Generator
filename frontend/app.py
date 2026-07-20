"""
app.py

AI Meeting Notes Generator
Frontend using Streamlit

Author: Harsh Chauhan
"""

import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# ==============================
# Configuration
# ==============================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Meeting Notes Generator",
    page_icon="📝",
    layout="wide"
)

# ==============================
# Session State
# ==============================

if "summary" not in st.session_state:
    st.session_state.summary = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "meeting_uploaded" not in st.session_state:
    st.session_state.meeting_uploaded = False

# ==============================
# Custom CSS
# ==============================

st.markdown("""
<style>

.main-title{
    font-size:42px;
    font-weight:bold;
    color:#2563eb;
}

.section{
    background:#f8f9fa;
    padding:15px;
    border-radius:12px;
    margin-bottom:20px;
}

.metric-box{
    background:#f0f4ff;
    padding:12px;
    border-radius:10px;
}

.chat-user{
    background:#DCF8C6;
    padding:10px;
    border-radius:8px;
    margin-top:10px;
}

.chat-ai{
    background:#F1F1F1;
    padding:10px;
    border-radius:8px;
    margin-bottom:10px;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# Sidebar
# ==============================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
        width=120
    )

    st.title("AI Meeting Notes")

    st.markdown("---")

    st.write("### Features")

    st.write("✅ Upload Meeting Transcript")
    st.write("✅ AI Summary")
    st.write("✅ Action Items")
    st.write("✅ Decisions")
    st.write("✅ Risks")
    st.write("✅ Deadlines")
    st.write("✅ Participants")
    st.write("✅ Meeting Chat")
    st.write("✅ Download Minutes")

    st.markdown("---")

    st.info(
        "Powered by FastAPI + Gemini + LangChain + FAISS"
    )

# ==============================
# Header
# ==============================

st.markdown(
    '<p class="main-title">📝 AI Meeting Notes Generator</p>',
    unsafe_allow_html=True
)

st.caption(
    "Generate meeting summaries, action items and ask questions about your meetings."
)

st.divider()

# ==============================
# Upload Section
# ==============================

st.subheader("Upload Meeting Transcript")

uploaded_file = st.file_uploader(
    "Supported formats",
    type=[
        "txt",
        "pdf",
        "docx"
    ]
)

col1, col2 = st.columns(2)

upload_btn = col1.button(
    "Upload Meeting",
    use_container_width=True
)

summary_btn = col2.button(
    "Generate Summary",
    use_container_width=True
)

# ==============================
# Upload API
# ==============================

if upload_btn:

    if uploaded_file is None:

        st.warning(
            "Please upload a meeting transcript."
        )

    else:

        with st.spinner(
            "Uploading meeting..."
        ):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file,
                    uploaded_file.type
                )
            }

            try:

                response = requests.post(
                    f"{API_URL}/upload",
                    files=files
                )

                if response.status_code == 200:

                    st.success(
                        "Meeting uploaded successfully."
                    )

                    st.session_state.meeting_uploaded = True

                else:

                    st.error(
                        response.json()["detail"]
                    )

            except Exception as e:

                st.error(str(e))

# ==============================
# Generate Summary
# ==============================

if summary_btn:

    if not st.session_state.meeting_uploaded:

        st.warning(
            "Upload a meeting first."
        )

    else:

        with st.spinner(
            "Generating AI Summary..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/summary"
                )

                if response.status_code == 200:

                    data = response.json()

                    st.session_state.summary = data

                else:

                    st.error(
                        response.json()["detail"]
                    )

            except Exception as e:

                st.error(str(e))

# ==============================
# Display Summary
# ==============================

if st.session_state.summary:

    result = st.session_state.summary

    st.divider()

    st.header("Meeting Summary")

    st.markdown(
        f"### {result.get('meeting_title','Meeting')}"
    )

    st.write(result.get("summary",""))

    st.divider()

    # ==========================
    # Metrics
    # ==========================

    m1,m2,m3,m4 = st.columns(4)

    m1.metric(
        "Participants",
        len(
            result.get(
                "participants",
                []
            )
        )
    )

    m2.metric(
        "Action Items",
        len(
            result.get(
                "action_items",
                []
            )
        )
    )

    m3.metric(
        "Decisions",
        len(
            result.get(
                "decisions",
                []
            )
        )
    )

    m4.metric(
        "Risks",
        len(
            result.get(
                "risks",
                []
            )
        )
    )

    st.divider()

    # ==========================
    # Participants
    # ==========================

    st.subheader("Participants")

    participants = result.get(
        "participants",
        []
    )

    if participants:

        cols = st.columns(4)

        for index,name in enumerate(participants):

            cols[index%4].success(name)

    else:

        st.info("No participants detected.")

    st.divider()

    # ==========================
    # Discussion Points
    # ==========================

    st.subheader("Discussion Points")

    points = result.get(
        "discussion_points",
        []
    )

    if points:

        for point in points:

            st.markdown(f"- {point}")

    else:

        st.info("No discussion points found.")

    st.divider()

    # ==========================
    # Action Items
    # ==========================

    st.subheader("Action Items")

    action_items = result.get("action_items", [])

    if action_items:

        rows = []

        for item in action_items:

            rows.append(
                {
                    "Task": item.get("task", ""),
                    "Owner": item.get("owner", ""),
                    "Deadline": item.get("deadline", "")
                }
            )

        df = pd.DataFrame(rows)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No action items detected.")

    st.divider()

    # ==========================
    # Decisions
    # ==========================

    st.subheader("Decisions")

    decisions = result.get("decisions", [])

    if decisions:

        for decision in decisions:

            st.success(decision)

    else:

        st.info("No decisions detected.")

    st.divider()

    # ==========================
    # Risks
    # ==========================

    st.subheader("Risks")

    risks = result.get("risks", [])

    if risks:

        for risk in risks:

            st.warning(risk)

    else:

        st.success("No risks detected.")

    st.divider()

    # ==========================
    # Next Steps
    # ==========================

    st.subheader("Next Steps")

    next_steps = result.get("next_steps", [])

    if next_steps:

        for step in next_steps:

            st.markdown(f"✅ {step}")

    else:

        st.info("No next steps available.")

    st.divider()

    # ==========================
    # Keywords
    # ==========================

    st.subheader("Keywords")

    keywords = result.get("keywords", [])

    if keywords:

        cols = st.columns(4)

        for index, keyword in enumerate(keywords):

            cols[index % 4].info(keyword)

    else:

        st.info("No keywords extracted.")

    st.divider()

    # ==========================
    # Follow-up Date
    # ==========================

    follow_up = result.get("follow_up_date", "")

    st.subheader("Follow-up Date")

    if follow_up:

        st.success(follow_up)

    else:

        st.info("Not specified.")

# =====================================================
# Chat Section
# =====================================================

st.divider()

st.header("💬 Chat With Meeting")

question = st.text_input(
    "Ask a question about the meeting"
)

ask_button = st.button(
    "Ask AI",
    use_container_width=True
)

if ask_button:

    if question.strip() == "":

        st.warning("Enter a question.")

    else:

        with st.spinner("Thinking..."):

            try:

                response = requests.post(

                    f"{API_URL}/chat",

                    json={
                        "question": question
                    }

                )

                if response.status_code == 200:

                    answer = response.json()["answer"]

                    st.session_state.chat_history.append(
                        {
                            "question": question,
                            "answer": answer
                        }
                    )

                else:

                    st.error(
                        response.json()["detail"]
                    )

            except Exception as e:

                st.error(str(e))

# =====================================================
# Chat History
# =====================================================

if st.session_state.chat_history:

    st.subheader("Conversation")

    for chat in reversed(st.session_state.chat_history):

        st.markdown(
            f"""
<div class='chat-user'>
<b>You:</b><br>
{chat["question"]}
</div>
""",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
<div class='chat-ai'>
<b>AI:</b><br>
{chat["answer"]}
</div>
""",
            unsafe_allow_html=True
        )

# =====================================================
# Download Meeting Minutes
# =====================================================

if st.session_state.summary:

    summary = st.session_state.summary

    meeting_minutes = f"""
Meeting Title:
{summary.get('meeting_title','')}

Participants:
{', '.join(summary.get('participants', []))}

Summary:
{summary.get('summary','')}

Discussion Points:
"""

    for point in summary.get(
        "discussion_points",
        []
    ):

        meeting_minutes += f"\n- {point}"

    meeting_minutes += "\n\nAction Items:\n"

    for item in summary.get(
        "action_items",
        []
    ):

        meeting_minutes += (
            f"\n- {item.get('task','')} "
            f"({item.get('owner','')}) "
            f"Deadline: {item.get('deadline','')}"
        )

    meeting_minutes += "\n\nDecisions:\n"

    for decision in summary.get(
        "decisions",
        []
    ):

        meeting_minutes += f"\n- {decision}"

    meeting_minutes += "\n\nRisks:\n"

    for risk in summary.get(
        "risks",
        []
    ):

        meeting_minutes += f"\n- {risk}"

    meeting_minutes += "\n\nNext Steps:\n"

    for step in summary.get(
        "next_steps",
        []
    ):

        meeting_minutes += f"\n- {step}"

    meeting_minutes += f"""

Follow-up Date:
{summary.get('follow_up_date','')}

Generated On:
{datetime.now().strftime("%d-%m-%Y %H:%M")}
"""

    st.divider()

    st.download_button(

        label="📥 Download Meeting Minutes",

        data=meeting_minutes,

        file_name="meeting_minutes.txt",

        mime="text/plain",

        use_container_width=True

    )

# =====================================================
# Footer
# =====================================================

st.divider()

st.caption(
    "AI Meeting Notes Generator • FastAPI • Streamlit • LangChain • Google Gemini • FAISS"
)