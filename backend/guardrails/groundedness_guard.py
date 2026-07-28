from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from .groundedness_model import GroundednessResult
from .groundedness_prompt import groundedness_prompt

from langsmith import traceable

load_dotenv()

validator_llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
).with_config(
    {
        "run_name": "Groq Groundedness Validator"
    }
).with_structured_output(GroundednessResult)


prompt = ChatPromptTemplate.from_template(
    groundedness_prompt
)

chain = prompt | validator_llm


@traceable(name="Groundedness Guard")
def analyze_groundedness(context, answer):

    result = chain.invoke(
        {
            "context": context,
            "answer": answer
        }
    )

    return result

if __name__ == "__main__":

    context = """
Employees receive 15 annual leaves.
"""

    answer = """
Employees receive 20 annual leaves.
"""

    result = analyze_groundedness(
        context,
        answer
    )

    print(result)