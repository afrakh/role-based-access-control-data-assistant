import csv
from pathlib import Path

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from ..rag_chain import ask
from ..dataset import EVALUATION_DATASET

from .judge_model import EvaluationScore
from .judge_prompt import judge_prompt


load_dotenv()


judge_llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
).with_config(
    {
        "run_name": "RAG Evaluator Judge"
    }
).with_structured_output(EvaluationScore)


judge_prompt_template = ChatPromptTemplate.from_template(
    judge_prompt
)

judge_chain = judge_prompt_template | judge_llm


OUTPUT_PATH = Path(__file__).parent / "evaluation_results.csv"


def evaluate_sample(sample):

    response = ask(

        question=sample.question,

        role=sample.role,

    )

    generated_answer = response["answer"]

    score = judge_chain.invoke(

        {

            "question": sample.question,

            "reference_answer": sample.reference_answer,

            "generated_answer": generated_answer,

        }

    )
    print("RAW SCORE:", score)

    return {

        "role": sample.role,

        "question": sample.question,

        "reference_answer": sample.reference_answer,

        "generated_answer": generated_answer,

        "faithfulness": score.faithfulness,

        "relevance": score.relevance,

        "conciseness": score.conciseness,

        "verdict": score.verdict,

        "explanation": score.explanation,

        "pipeline_grounded": (

            response["groundedness"]["grounded"]

            if response["groundedness"]

            else "N/A"

        ),

        "prompt_guard_allowed": (

            response["prompt_guard"]["allow"]

            if response["prompt_guard"]

            else "N/A"

        ),

    }


def run_evaluation():

    results = []

    total = len(EVALUATION_DATASET)

    for index, sample in enumerate(EVALUATION_DATASET, start=1):

        print(f"[{index}/{total}] Evaluating: {sample.question}")

        result = evaluate_sample(sample)

        results.append(result)

    fieldnames = list(results[0].keys())

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(results)

    print(f"\nResults saved to {OUTPUT_PATH}")

    print_summary(results)


def print_summary(results):

    roles = sorted(set(r["role"] for r in results))

    print("\n" + "=" * 60)

    print("SUMMARY BY ROLE")

    print("=" * 60)

    for role in roles:

        role_results = [r for r in results if r["role"] == role]

        count = len(role_results)

        avg_faithfulness = sum(r["faithfulness"] for r in role_results) / count

        avg_relevance = sum(r["relevance"] for r in role_results) / count

        avg_conciseness = sum(r["conciseness"] for r in role_results) / count

        pass_count = sum(1 for r in role_results if r["verdict"] == "PASS")

        print(f"\nRole: {role} ({count} questions)")

        print(f"  Faithfulness : {avg_faithfulness:.2f}")

        print(f"  Relevance    : {avg_relevance:.2f}")

        print(f"  Conciseness  : {avg_conciseness:.2f}")

        print(f"  Pass rate    : {pass_count}/{count}")


if __name__ == "__main__":

    run_evaluation()