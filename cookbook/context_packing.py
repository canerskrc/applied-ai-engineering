"""python -m cookbook.context_packing"""
from aae.context import build_context, grounded_prompt
from aae.retrieval import Document

if __name__ == "__main__":
    records = [Document("p1", "Refunds require a receipt")]
    print(grounded_prompt("Is a receipt needed?", build_context(records, 20)))
