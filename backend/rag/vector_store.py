
import faiss
import numpy as np
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer


class ResearchVectorStore:

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        self.dimension = 384

        # Persistent database directory
        self.db_path = Path(__file__).resolve().parent / "faiss_db"
        self.db_path.mkdir(parents=True, exist_ok=True)

        self.index_file = self.db_path / "research.index"
        self.documents_file = self.db_path / "documents.json"

        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []

        # Load previously saved research
        self.load()

    def add_documents(self, documents):

        if not documents:
            return

        # Avoid storing duplicate documents
        new_documents = [
            doc for doc in documents
            if doc not in self.documents
        ]

        if not new_documents:
            return

        embeddings = self.model.encode(
            new_documents,
            convert_to_numpy=True
        )

        embeddings = np.asarray(
            embeddings,
            dtype="float32"
        )

        self.index.add(embeddings)
        self.documents.extend(new_documents)

        # Save automatically
        self.save()

    def search(self, query, top_k=3):

        if self.index.ntotal == 0:
            return []

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        )

        distances, indices = self.index.search(
            query_embedding,
            min(top_k, self.index.ntotal)
        )

        results = []

        for idx in indices[0]:
            if idx >= 0:
                results.append(self.documents[idx])

        return results

    def save(self):

        faiss.write_index(
            self.index,
            str(self.index_file)
        )

        with open(
            self.documents_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.documents,
                file,
                ensure_ascii=False,
                indent=4
            )

    def load(self):

        if self.index_file.exists() and self.documents_file.exists():

            self.index = faiss.read_index(
                str(self.index_file)
            )

            with open(
                self.documents_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.documents = json.load(file)

            if self.index.ntotal != len(self.documents):
                raise ValueError(
                    "FAISS index and document count do not match."
                )

            print("Previous research loaded successfully!")

    def clear(self):

        self.index.reset()
        self.documents = []

        self.save()
