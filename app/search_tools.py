class SearchTool:
    def __init__(self, index):
        self.index = index

    def text_search(self, query: str) -> list[dict]:
        """Search the uv documentation.

        Args:
            query: A few keywords, for example "development dependencies".
        """
        results = self.index.search(query, num_results=3)
        return [
            {"filename": r["filename"], "content": r["content"][:1000]}
            for r in results
        ]
