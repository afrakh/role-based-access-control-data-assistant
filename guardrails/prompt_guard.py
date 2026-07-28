from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from guardrails.models import PromptGuardResult
from guardrails.prompt import prompt

from langsmith import traceable

load_dotenv()


guard_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
).with_config(
    {
        "run_name": "Gemini Prompt Guard"
    }
).with_structured_output(PromptGuardResult)


prompt_temp = ChatPromptTemplate.from_template(prompt)


chain = prompt_temp | guard_llm


@traceable(name="Prompt Guard")
def analyze_prompt(question: str) -> PromptGuardResult:

    result = chain.invoke(
        {
            "question": question
        }
    )

    return result

if __name__ == "__main__":
    while True:
        q = input("Question: ")
        result = analyze_prompt(q)
        print(result)