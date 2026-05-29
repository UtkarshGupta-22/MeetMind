# MeetMind

### AI-Powered Meeting Intelligence Platform

MeetMind is an advanced AI meeting assistant that transforms long meetings, podcasts, lectures, interviews, and discussions into actionable business intelligence.

Built using Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), Whisper-based transcription, and Streamlit, MeetMind enables users to transcribe, summarize, analyze, query, and extract valuable insights from any meeting recording or YouTube video.

---

## Overview

MeetMind eliminates the need to manually review lengthy meetings by automatically generating:

* Professional meeting summaries
* Executive (CEO) briefs
* Action items
* Key decisions
* Open questions
* Risk analysis
* Follow-up emails
* Interactive meeting chat
* Transcript search
* Analytics dashboards
* Word cloud visualizations
* Exportable reports

The platform is designed for:

* Business Teams
* Startup Founders
* Project Managers
* Product Teams
* Researchers
* Students
* Interview Analysis
* Client Meetings
* Technical Discussions

---

## Key Features

### 1. Audio & Video Processing

MeetMind supports:

* YouTube URLs
* Local audio files
* Local video files

Supported formats include:

* MP3
* WAV
* MP4
* M4A
* MOV

The system automatically extracts audio and prepares it for transcription.

---

### 2. AI Transcription

Powered by OpenAI Whisper.

Capabilities:

* Accurate speech-to-text conversion
* Long meeting support
* Chunked audio processing
* English support
* Hinglish support

---

### 3. Professional Meeting Summaries

Automatically generates structured summaries including:

* Key discussion points
* Important takeaways
* Strategic insights
* Conclusions

This allows users to understand a 1-hour meeting within minutes.

---

### 4. Executive (CEO) Brief

Generates high-level business-focused summaries designed for:

* Founders
* Executives
* Managers
* Stakeholders

Outputs:

* Strategic overview
* Business implications
* Key outcomes
* Recommended focus areas

---

### 5. Action Item Extraction

Automatically identifies:

* Assigned tasks
* Deliverables
* Follow-ups
* Next steps

Example:

* Prepare pricing proposal
* Schedule client demo
* Review product roadmap

---

### 6. Key Decision Extraction

Identifies important decisions made during discussions.

Examples:

* Budget approved
* Product launch postponed
* Architecture finalized

---

### 7. Open Question Detection

Detects unresolved questions requiring further discussion.

Examples:

* Should pricing be revised?
* Which vendor should be selected?
* What deployment timeline is feasible?

---

### 8. Risk Analysis

AI-powered identification of:

* Project risks
* Resource constraints
* Dependencies
* Delays
* Blockers

Useful for project management and leadership reviews.

---

### 9. AI Follow-Up Email Generator

Automatically drafts professional follow-up emails based on meeting discussions.

Includes:

* Summary
* Next steps
* Responsibilities
* Follow-up requests

---

### 10. Meeting Intelligence Chat

Powered by Retrieval-Augmented Generation (RAG).

Users can ask:

* What were the main takeaways?
* What pricing changes were discussed?
* What risks were identified?
* Summarize the discussion in 5 bullet points.

The AI answers using meeting-specific context.

---

### 11. Transcript Search

Quickly locate:

* Keywords
* Topics
* Names
* Decisions

Without manually reading the entire transcript.

---

### 12. Analytics Dashboard

Automatically generates meeting metrics:

* Total words
* Sentence count
* Estimated duration
* Number of action items
* Number of decisions
* Number of questions

---

### 13. Word Cloud Visualization

Visual representation of the most discussed concepts and topics.

Helps users identify:

* Discussion themes
* Frequently mentioned concepts
* Key business topics

---

### 14. PDF Report Export

Generate downloadable meeting reports containing:

* Summary
* Action Items
* Decisions
* Questions
* Executive Brief
* Risk Analysis

---

## System Architecture

```text
User Input
      │
      ▼
Audio / Video Processing
      │
      ▼
Whisper Transcription
      │
      ▼
Transcript Generation
      │
      ├── Summary Generator
      ├── Executive Brief Generator
      ├── Action Item Extractor
      ├── Decision Extractor
      ├── Question Extractor
      ├── Risk Analyzer
      ├── Follow-up Email Generator
      │
      ▼
Vector Database (ChromaDB)
      │
      ▼
RAG Chat Engine
      │
      ▼
Streamlit Dashboard
```

---

## Technology Stack

### Frontend

* Streamlit
* HTML
* CSS

### AI & LLM

* Mistral AI
* LangChain
* Whisper

### Vector Database

* ChromaDB

### Data Processing

* Python
* Regex
* NumPy

### Visualization

* Matplotlib
* WordCloud

### Report Generation

* ReportLab

---

## Project Structure

```text
MeetMind/
│
├── app.py
├── main.py
├── requirements.txt
│
├── core/
│   ├── analytics.py
│   ├── executive_summary.py
│   ├── extractor.py
│   ├── followup_email.py
│   ├── meeting_insights.py
│   ├── pdf_export.py
│   ├── rag_engine.py
│   ├── risk_detector.py
│   ├── summarizer.py
│   ├── transcriber.py
│   ├── vector_store.py
│   └── wordcloud_generator.py
│
└── utils/
    └── audio_processor.py
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/UtkarshGupta-22/MeetMind.git

cd MeetMind
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
MISTRAL_API_KEY=YOUR_API_KEY
```

---

## Run Application

```bash
streamlit run app.py
```

Application will launch locally in your browser.

---

## Sample Workflow

1. Paste YouTube URL
2. Select language
3. Click Analyze
4. AI transcribes meeting
5. Summary generated
6. Decisions extracted
7. Risks identified
8. Chat with meeting
9. Export PDF report

---

## Future Roadmap

### Version 1.1

* Hallucination reduction
* Improved risk detection
* Better meeting analytics

### Version 1.2

* Suggested AI questions
* Meeting tags
* Meeting scorecard
* Meeting type detection

### Version 2.0

* Multi-meeting memory
* Team workspace
* Meeting comparison
* Speaker analytics
* Sentiment analysis
* Cloud deployment

---

## Author

Utkarsh Gupta

B.Tech Computer Science (Data Science)

PSIT Kanpur

GitHub:
https://github.com/UtkarshGupta-22

---

## License

This project is released under the MIT License.

---

## Acknowledgements

* OpenAI Whisper
* Mistral AI
* LangChain
* ChromaDB
* Streamlit
* ReportLab
* WordCloud
