import markdown
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuickscribeRequest(BaseModel):
    title: str
    notes: str


class QuickscribeResponse(BaseModel):
    markdown: str
    html: str


system_prompt = """You are a meeting notes expert. Generate structured meeting minutes with:
- Executive Summary
- Key Decisions Made
- Action Items (with owners & deadlines)
- Risks/Concerns
- Next Meeting Topics

Output ONLY valid markdown with these exact headings."""


def user_prompt_for(request: QuickscribeRequest) -> str:
    return f"""Title: {request.title}
Notes:
{request.notes}

Generate meeting minutes:"""


@app.post("/api/quickscribe", response_model=QuickscribeResponse)
def quickscribe_generate(request: QuickscribeRequest):
    """Generate meeting minutes and return both markdown and HTML."""
    client = OpenAI()

    user_prompt = user_prompt_for(request)
    prompt = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=prompt,
        stream=False,
    )

    markdown_content = response.choices[0].message.content
    html_content = markdown.markdown(markdown_content)

    return QuickscribeResponse(markdown=markdown_content, html=html_content)


@app.post("/api/quickscribe/stream")
def quickscribe_stream(request: QuickscribeRequest):
    """Stream meeting minutes generation."""
    client = OpenAI()

    user_prompt = user_prompt_for(request)
    prompt = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=prompt,
        stream=True,
    )

    def event_stream():
        for chunk in stream:
            text = chunk.choices[0].delta.content
            if text:
                lines = text.split("\n")
                for line in lines[:-1]:
                    yield f"data: {line}\n\n"
                    yield "data:  \n"
                yield f"data: {lines[-1]}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


@app.get("/health")
def health_check():
    return {"status": "healthy"}
