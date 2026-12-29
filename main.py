import os

from dotenv import load_dotenv
from exa_py import Exa


def search(query: str, num_results: int = 10) -> None:
    load_dotenv()
    api_key = os.getenv("EXA_API_KEY")
    if not api_key:
        raise RuntimeError("EXA_API_KEY is missing. Add it to .env.")

    exa = Exa(api_key=api_key)
    response = exa.search(query, num_results=num_results)

    for index, result in enumerate(response.results, start=1):
        print(f"{index}. {result.title}")
        print(f"   {result.url}")


def main() -> None:
    query = input("Search: ").strip()
    if not query:
        raise ValueError("Search query cannot be empty.")
    search(query)


if __name__ == "__main__":
    main()