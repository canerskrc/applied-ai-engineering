"""python -m cookbook.retrieval_baseline"""
from aae.retrieval import Document, rank

if __name__ == "__main__":
    corpus = [Document("p1", "Refunds require a receipt"),
              Document("p2", "Password reset requires identity verification")]
    for doc, score in rank("refund receipt", corpus):
        print(doc.id, round(score, 3), doc.text)
