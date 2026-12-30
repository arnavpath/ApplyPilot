import httpx
import os
import dotenv
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from pypdf import PdfReader
from details import Details
from openai import OpenAI


class Main:
    def __init__(self):
        dotenv.load_dotenv()

        self.model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            encode_kwargs={"normalize_embeddings": True}
        )
        self.llm = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

        self.vectorstore = Chroma(
            collection_name="Jobs",
            persist_directory="./Jobs",
            embedding_function=self.model,
            collection_metadata={'hnsw:space': 'cosine'}
        )
        self.newmsg = [{
            "role": "system",
            "content": """
    Evaluate the candidate's profile against the job description.

    Assess technical skills, education, work experience
    and mandatory eligibility requirements.

    Provide a match score between 0 and 100 based on
    how closely the candidate meets the job requirements.

    Distinguish mandatory requirements from preferred
    qualifications.

    Do not assume or invent missing candidate information.
    Do not penalize experience duration unless the job
description specifies a minimum experience requirement.

Distinguish missing qualifications from unverified
qualifications.

Return null for eligibility when mandatory qualifications
require candidate confirmation.

    Return only valid JSON containing:
    - eligible: boolean or null if uncertain
    - match_score: integer between 0 and 100
    - matching_skills: list of strings
    - missing_skills: list of strings
    - reason: string
    - requires_confirmation: list of strings
    """
        }]
        self.messages = [{
            "role": "system",
            "content": f"""
    Extract candidate information from the given resume
    using the following schema:
    {Details.model_json_schema()}

    Return only valid JSON.
    Do not invent missing information.
    """
        }]

    def fetch_details(self, file):
        resume = self.pdfreader(file)
        messages = self.messages + [{"role": "user", "content": resume}]

        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-120b",
            temperature=0,
            messages=messages,
            response_format={"type": "json_object"}
        )
        return Details.model_validate_json(
            response.choices[0].message.content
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

    def pdfreader(self, file_name):
        text = []
        reader = PdfReader(file_name)
        for page in reader.pages:
            text.append(page.extract_text() or '')
        return "\n".join(text)

    def eval(self, candidate, description):
        msg = self.newmsg + \
            [{"role": "user", "content": f'''candidate details {candidate.model_dump_json()}
job description {description}'''}]
        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-120b",
            temperature=0,
            messages=msg,
            response_format={"type": "json_object"}

        )
        return response.choices[0].message.content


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
    candidate = main.fetch_details("ArnavPathelaResume.pdf")

    for doc, score in result:
        print(doc.page_content)
        print(doc.metadata["company"])
        print("cosine distance", score)

        evaluation = main.eval(candidate, doc.page_content)
        print(evaluation)


if __name__ == "__main__":
    main()
