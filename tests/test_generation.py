
from rag.generation import answer_question

questions = [
    "When was Carthage founded?",
    "What makes Djerba a cultural landscape?",
    "What was the purpose of the amphitheatre of El Jem?",
    "What are the characteristics of the Medina of Tunis?",
    "What is the price of a hotel in Djerba?",
]

for question in questions:
    print("\n" + "=" * 80)
    print("QUESTION:", question)

    result = answer_question(question, k=4)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source, page in result["sources"]:
        print(f"- {source}, page {page}")

    print("\nSUFFICIENT INFORMATION:", result["sufficient"])
