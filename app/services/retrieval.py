from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

model = SentenceTransformer('all-MiniLM-L6-v2')

documents = [
    "Users can reset debit card PIN using the mobile app.",
    "ATM services are available 24/7.",
    "Internet banking can be activated through the bank portal."
]

tokenized_docs = [doc.split() for doc in documents]

bm25 = BM25Okapi(tokenized_docs)


def retrieve_documents(query):

    query_tokens = query.split()

    bm25_scores = bm25.get_scores(query_tokens)

    query_embedding = model.encode(query)

    best_doc = documents[bm25_scores.argmax()]

    return [best_doc]
