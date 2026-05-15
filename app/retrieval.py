import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class CatalogRetriever:
    def __init__(self, catalog):
        self.catalog = catalog
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.documents = [self._create_document(item) for item in catalog]
        embeddings = self.model.encode(self.documents)
        self.embeddings = np.array(embeddings, dtype="float32")

    def _create_document(self, item):
        return f'''
        Name: {item.get("name", "")}
        Description: {item.get("description", "")}
        Skills: {", ".join(item.get("keys", []))}
        Job Levels: {", ".join(item.get("job_levels", []))}
        Duration: {item.get("duration", "")}
        '''

    def search(self, query, top_k=10):
        query_embedding = self.model.encode([query])
        query_embedding = np.array(query_embedding, dtype="float32")

        similarity_scores = cosine_similarity(query_embedding, self.embeddings)[0]
        top_k = min(top_k, len(self.catalog))
        indices = np.argsort(-similarity_scores)[:top_k]

        return [self.catalog[idx] for idx in indices]
