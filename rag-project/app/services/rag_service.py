import time

from app.retriever.retriever import Retriever
from app.llm.prompt_builder import PromptBuilder
from app.llm.generator import OllamaGenerator


class RAGService:
    """
    Complete Retrieval-Augmented Generation pipeline.
    """

    def __init__(
        self,
        retriever: Retriever,
        prompt_builder: PromptBuilder,
        generator: OllamaGenerator,
    ):
        self.retriever = retriever
        self.prompt_builder = prompt_builder
        self.generator = generator

    def ask(
        self,
        question: str,
        top_k: int = 3,
    ) -> dict:

        start = time.time()

        print("=" * 60)
        print("QUESTION :", question)
        print("=" * 60)

        # Retrieve documents
        retrieved_docs = self.retriever.retrieve(
            query=question,
            top_k=top_k,
        )

        print("Retrieved Documents")
        print(retrieved_docs)

        # Build prompt
        prompt = self.prompt_builder.build_prompt(
            question=question,
            retrieved_documents=retrieved_docs,
        )

        print("\nPrompt Built Successfully")

        # Generate Answer
        answer = self.generator.generate(prompt)

        print("\nGenerated Answer")
        print(answer)

        processing_time = round(time.time() - start, 2)

        # Build Sources
        sources = []

        for doc in retrieved_docs:

            sources.append(
                {
                    "index": doc["index"],
                    "score": round(doc["score"], 4),
                    "preview": doc["document"][:250] + "...",
                }
            )

        print("=" * 60)
        print("SUCCESS")
        print("=" * 60)

        return {
            "question": question,
            "answer": answer,
            "sources": sources,
            "processing_time": f"{processing_time} sec",
        }