"""
rag_engine.py

AI Meeting Notes Generator

Features
--------
- Create FAISS Vector Store
- Load Existing Vector Store
- Semantic Search
- Question Answering using Gemini
- Source Retrieval

Author: Harsh Chauhan
"""

import logging
from pathlib import Path
from typing import List

from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS

from langchain_core.documents import Document

from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI
)

from langchain_core.prompts import PromptTemplate

from config import settings

from prompts import RAG_PROMPT
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    RAG_PROMPT
)

logger = logging.getLogger(__name__)


VECTOR_STORE_PATH = Path("vector_store")

VECTOR_STORE_PATH.mkdir(exist_ok=True)


class MeetingRAG:

    def __init__(self):

        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=settings.GOOGLE_API_KEY
        )

        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.2,
            convert_system_message_to_human=True
        )

        self.vector_store = None

    # -----------------------------------------------------

    def create_vector_store(
        self,
        transcript: str
    ) -> None:
        """
        Create FAISS database from transcript.
        """

        try:

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )

            documents = splitter.create_documents(
                [transcript]
            )

            self.vector_store = FAISS.from_documents(
                documents,
                self.embeddings
            )

            self.vector_store.save_local(
                str(VECTOR_STORE_PATH)
            )

            logger.info("Vector store created successfully.")

        except Exception as e:

            logger.exception(e)

            raise Exception(
                f"Failed to create vector database : {str(e)}"
            )

    # -----------------------------------------------------

    def load_vector_store(self):

        try:

            self.vector_store = FAISS.load_local(
                str(VECTOR_STORE_PATH),
                self.embeddings,
                allow_dangerous_deserialization=True
            )

            logger.info("Vector store loaded.")

        except Exception as e:

            logger.exception(e)

            raise Exception(
                "Vector store not found."
            )

    # -----------------------------------------------------

    def similarity_search(
        self,
        query: str,
        k: int = 4
    ) -> List[Document]:

        if self.vector_store is None:
            self.load_vector_store()

        return self.vector_store.similarity_search(
            query,
            k=k
        )

    # -----------------------------------------------------

    def ask_question(
        self,
        question: str
    ) -> str:

        try:

            docs = self.similarity_search(question)

            context = "\n\n".join(
                [
                    doc.page_content
                    for doc in docs
                ]
            )

            prompt = PromptTemplate.from_template(
                """
You are an AI Meeting Assistant.

Use ONLY the provided meeting transcript.

If the answer is unavailable,
reply:

"I couldn't find that information in the meeting transcript."

Meeting Transcript

{context}

Question

{question}

Answer:
"""
            )

            chain = prompt | self.llm

            response = chain.invoke(

                {
                    "context": context,
                    "question": question
                }

            )

            return response.content

        except Exception as e:

            logger.exception(e)

            raise Exception(
                f"Question answering failed : {str(e)}"
            )

    # -----------------------------------------------------

    def retrieve_context(
        self,
        query: str
    ) -> List[str]:

        docs = self.similarity_search(query)

        return [

            doc.page_content

            for doc in docs

        ]


rag = MeetingRAG()


# ---------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------

def build_vector_store(
    transcript: str
):

    rag.create_vector_store(transcript)


def answer_question(
    question: str
):

    return rag.ask_question(question)


def search_transcript(
    query: str
):

    return rag.retrieve_context(query)