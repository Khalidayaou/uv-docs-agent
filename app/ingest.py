from gitsource import GithubRepositoryDataReader, chunk_documents
from minsearch import Index


def index_data(repo_owner, repo_name):
    reader = GithubRepositoryDataReader(
        repo_owner=repo_owner,
        repo_name=repo_name,
        allowed_extensions={"md", "mdx"},
    )
    docs = [f.parse() for f in reader.read() if f.filename.startswith("docs/")]
    chunks = chunk_documents(docs, size=2000, step=1000)

    index = Index(text_fields=["content", "title", "description", "filename"])
    index.fit(chunks)
    return index
