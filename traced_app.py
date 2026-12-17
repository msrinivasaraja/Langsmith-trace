import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def verify_tracing_env() -> None:
    """Quick pre-flight check so you don't hunt the dashboard for missing runs."""
    tracing_on = os.getenv("LANGCHAIN_TRACING_V2", "").lower() == "true" or (
        os.getenv("LANGSMITH_TRACING", "").lower() == "true"
    )
    has_key = bool(os.getenv("LANGCHAIN_API_KEY") or os.getenv("LANGSMITH_API_KEY"))
    project = os.getenv("LANGCHAIN_PROJECT") or os.getenv("LANGSMITH_PROJECT") or "default"

    if not tracing_on or not has_key:
        print(
            f"[WARN] Tracing appears OFF or missing API key "
            f"(tracing_on={tracing_on}, has_key={has_key})."
        )
    else:
        print(f"[INFO] Tracing enabled -> LangSmith project: '{project}'")


def main() -> None:
    verify_tracing_env()

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

    prompts = [
        "In one sentence, explain what an API rate limit is.",
        (
            "Compare synchronous vs. asynchronous HTTP requests in Python "
            "using a brief bulleted list covering use cases, pros, and cons."
        ),
        (
            "You are a senior backend engineer. Write a short code review checklist "
            "(5 items) for a Python FastAPI endpoint that accepts user file uploads "
            "and stores them in object storage, explaining the risk each item prevents."
        ),
    ]

    for idx, prompt in enumerate(prompts, start=1):
        print(f"\n--- Prompt {idx} ---")
        response = llm.invoke(prompt)
        print(response.content)


if __name__ == "__main__":
    main()