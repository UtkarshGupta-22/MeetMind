from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0.2
)

def detect_risks(transcript):

    prompt = ChatPromptTemplate.from_template("""
    Analyze this meeting transcript.

    Identify:

    - Project risks
    - Delays
    - Resource constraints
    - Dependencies
    - Open blockers

    Return concise bullet points.

    Transcript:
    {transcript}
    """)

    chain = prompt | llm

    return chain.invoke(
        {"transcript": transcript}
    ).content