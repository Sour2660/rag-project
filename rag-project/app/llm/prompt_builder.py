from typing import List


class PromptBuilder:
    """
    Builds prompts for the LLM using retrieved context.
    """

    def __init__(self):
        self.system_prompt = """
You are an intelligent AI assistant.

Rules:
1. Answer ONLY from the provided context.
2. Do not make up information.
3. If the answer is not present in the context,
   respond with:
   "I don't have enough information to answer that."
4. Keep answers clear and concise.
""".strip()

    def build_prompt(
        self,
        question: str,
        retrieved_documents: List[dict]
    ) -> str:
        """
        Build a prompt for the LLM.

        Args:
            question:
                User's question.

            retrieved_documents:
                Documents returned by the retriever.

        Returns:
            Final prompt string.
        """

        context = ""

        for i, doc in enumerate(retrieved_documents, start=1):
            context += f"[Document {i}]\n"
            context += doc["document"]
            context += "\n\n"

        prompt = f"""
{self.system_prompt}

=========================
Context
=========================

{context}

=========================
Question
=========================

{question}

=========================
Answer
=========================
"""

        return prompt.strip()