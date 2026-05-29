from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0.2
)

def generate_executive_summary(transcript):

    prompt = ChatPromptTemplate.from_template("""
    You are a senior executive assistant.

    Create a concise executive briefing from the meeting.

    Format:

    Executive Overview:
    ...

    Business Impact:
    ...

    Critical Decisions:
    ...

    Next Steps:
    ...

    Transcript:
    {transcript}
    """)

    chain = prompt | llm

    return chain.invoke(
        {"transcript": transcript}
    ).content