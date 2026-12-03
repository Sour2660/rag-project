from app.llm.generator import OllamaGenerator

generator = OllamaGenerator()

answer = generator.generate(
    """
Explain FAISS in simple words.
"""
)

print("\n========== AI RESPONSE ==========\n")
print(answer)