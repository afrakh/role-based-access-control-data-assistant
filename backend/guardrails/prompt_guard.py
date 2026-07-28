from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from .models import PromptGuardResult
from .prompt import prompt

from langsmith import traceable

load_dotenv()


guard_llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
).with_config(
    {
        "run_name": "Groq Prompt Guard"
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