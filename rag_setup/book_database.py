
"""
Script to convert books.csv to text format for RAG database.
Reads the CSV and creates formatted text documents for each book.
"""

import pandas as pd
from pathlib import Path


def create_book_text_database(csv_path: str, output_path: str):
    """
    Convert books CSV into a text file with formatted documents.
    Each book becomes a formatted text entry.
    """

    # Read the CSV
    df = pd.read_csv(csv_path, encoding="utf-8-sig")
    df.columns = df.columns.str.strip()

    documents = []

    for index, row in df.iterrows():

        # Create rich document text for semantic search
        document_text = f"""Book Name: {row['Name']}
Author: {row['Author']}
Genre: {row['Genre']}
Published Year: {row['Published Year']}

This is a {row['Genre']} book written by {row['Author']}.
It was published in {row['Published Year']}."""

        documents.append(document_text)

    # Write all documents to the output file
    with open(output_path, 'w', encoding='utf-8') as f:
        for i, doc in enumerate(documents):
            f.write(doc)

            # Add separator between documents
            if i < len(documents) - 1:
                f.write('\n\n---\n\n')

    print(f"Successfully created {output_path}")
    print(f"Converted {len(documents)} books from {csv_path}")

    return len(documents)


if __name__ == "__main__":

    # Define paths
    script_dir = Path(__file__).parent
    csv_path = script_dir.parent / "data" / "books.csv"
    output_path = script_dir.parent / "data" / "book_database.txt"

    # Create the text database
    num_books = create_book_text_database(
        str(csv_path),
        str(output_path)
    )

    print(f"\nOutput file location: {output_path}")
    print(f"Total books processed: {num_books}")
