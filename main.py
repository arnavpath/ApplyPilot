import httpx
import os
import dotenv
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from pypdf import PdfReader


class Main:
    def __init__(self):
        dotenv.load_dotenv()

        self.model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            encode_kwargs={"normalize_embeddings": True}
        )

        self.vectorstore = Chroma(
            collection_name="Jobs",
            persist_directory="./Jobs",
            embedding_function=self.model,
            collection_metadata={'hnsw:space': 'cosine'}
        )

    def fetch(self, role, country):
        r = httpx.get(
            f"https://api.adzuna.com/v1/api/jobs/{country}/search/1",
            params={
                "app_id": os.getenv("APP_ID"),
                "app_key": os.getenv("APP_KEY"),
                "results_per_page": 20,
                "what": role
            },
            timeout=10,

        )
        r.raise_for_status()
        return r.json()['results']

    def storejobs(self, jobs):
        docs = []
        ids = []
        for job in jobs:
            doc = Document(
                page_content=job['title'] + "\n" + job['description'],
                metadata={"company": job['company'].get('display_name'),
                          "url": job['redirect_url']
                          })
            docs.append(doc)
            ids.append(str(job['id']))
        if not docs:
            return None

        self.vectorstore.add_documents(docs, ids=ids)

    def search_jobs(self, query):
        return self.vectorstore.similarity_search_with_score(query, k=1)

    def pdfreader(file_name):
        text = []
        reader = PdfReader(file_name)
        for page in reader.pages:
            text.append(page.extract_text() or '')
        return "\n".join(text)


def main():
    userinput = input("What role are you targetting?")
    main = Main()
    country = input(
        "Which country are you looking for add initials (Eg - India -> in)").strip().lower()
    # app = main.fetch(userinput, country)

    app = [
        {
            "id": "test_1",
            "title": "AI Engineer",
            "description": "Experience with Python, LLMs, RAG and LangChain.",
            "company": {"display_name": "Company A"},
            "redirect_url": "https://example.com/job1"
        },
        {
            "id": "test_2",
            "title": "Backend Developer",
            "description": "Experience with Java, Spring Boot and SQL.",
            "company": {"display_name": "Company B"},
            "redirect_url": "https://example.com/job2"
        }
    ]

    main.storejobs(app)
    result = main.search_jobs(userinput)

    for doc, score in result:
        print(doc.page_content)
        print(doc.metadata['company'])
        print("cosine distance", score)


if __name__ == "__main__":
    main()
