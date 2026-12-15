
from rag.retrieval import retrieve

questions = [
    "When was Carthage founded?",
    "What makes Djerba a cultural landscape?",
    "What was the purpose of the amphitheatre of El Jem?",
    "What are the characteristics of the Medina of Tunis?"
]

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)

    results = retrieve(question, k=4)

    for i, chunk in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print("Source:", chunk["source"])
        print("Page:", chunk["page"])
        print("Similarity:", chunk["score"])
        print("Text:", chunk["text"][:300])
