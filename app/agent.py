from langchain_groq import ChatGroq

from app.config import GROQ_API_KEY, MODEL_NAME
from app.prompts import SYSTEM_PROMPT
from app.retriever import retrieve


llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL_NAME,
    temperature=0
)


def chat(messages):

    user_message = messages[-1].content

    recommendations = retrieve(user_message)

    if recommendations:

        reply = "Here are the best SHL assessments based on your requirements."

        return {
            "reply": reply,
            "recommendations": recommendations,
            "end_of_conversation": True
        }

    response = llm.invoke([
        (
            "system",
            SYSTEM_PROMPT
        ),
        (
            "human",
            user_message
        )
    ])

    return {
        "reply": response.content,
        "recommendations": [],
        "end_of_conversation": False
    }