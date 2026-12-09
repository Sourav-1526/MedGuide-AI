
from functools import lru_cache
from pinecone import Pinecone, ServerlessSpec
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import settings


@lru_cache()
def clients():
    if not settings.pinecone_api_key:
        raise ValueError("Pinecone API key is missing.")

    return Pinecone(api_key=settings.pinecone_api_key)


@lru_cache()
def embedding_model():
    return HuggingFaceEmbeddings(
        model_name=settings.groq_embed_model
    )


def ensure_index():
    pc = clients()

    if not pc.has_index(settings.pinecone_index):
        pc.create_index(
            name=settings.pinecone_index,
            dimension=384,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )

    return pc.Index(settings.pinecone_index)


def embed(texts):
    model = embedding_model()
    return model.embed_documents(texts)


def search_kb(query, top_k=5):
    index = ensure_index()
    vector = embedding_model().embed_query(query)

    result = index.query(
        vector=vector,
        top_k=top_k,
        include_metadata=True
    )

    return [
        {
            "page": m.metadata.get("page"),
            "text": m.metadata.get("text", ""),
            "score": round(m.score, 3),
            "source": "Gale Encyclopedia (2002)"
        }
        for m in result.matches if m.score >= 0.30
    ]
