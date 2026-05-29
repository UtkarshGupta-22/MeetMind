from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0.2
)

def generate_followup_email(transcript):

    prompt = ChatPromptTemplate.from_template("""
    Create a professional follow-up email for participants
    after this meeting.

    Include:

    Subject
    Greeting
    Meeting Summary
    Key Decisions
    Action Items
    Next Steps
    Closing

    Transcript:
    {transcript}
    """)

    chain = prompt | llm

    return chain.invoke(
        {"transcript": transcript}
    ).content