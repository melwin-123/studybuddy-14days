
import time
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)

from kotobaAI.chains import (
    summarise_chain,
    map_reduce_summarise
)


# ---------------------------------
# 1. LOAD DOCUMENTS
# ---------------------------------

data_folder = Path("data")

pdf_path = data_folder / "japanese_intro.pdf"

txt_files = list(data_folder.glob("*.txt"))

if not pdf_path.exists():
    raise FileNotFoundError("japanese_intro.pdf not found.")

if not txt_files:
    raise FileNotFoundError("No TXT file found in data folder.")

txt_path = txt_files[0]

web_url = "https://en.wikipedia.org/wiki/Hiragana"


# Load PDF
pdf_docs = PyPDFLoader(str(pdf_path)).load()
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150
)

pdf_chunks = splitter.split_documents(pdf_docs)

# Load TXT
txt_docs = TextLoader(
    str(txt_path),
    encoding="utf-8"
).load()

# Load web page
web_docs = WebBaseLoader(web_url).load()


# ---------------------------------
# 2. PRINT DOCUMENT COUNTS
# AND METADATA
# ---------------------------------

print("\n===== DOCUMENT COUNTS =====")

print("PDF documents:", len(pdf_docs))
print("TXT documents:", len(txt_docs))
print("Web documents:", len(web_docs))


print("\n===== PDF METADATA =====")

for doc in pdf_docs:
    print(doc.metadata)


print("\n===== TXT METADATA =====")

for doc in txt_docs:
    print(doc.metadata)


print("\n===== WEB METADATA =====")

for doc in web_docs:
    print(doc.metadata)


# ---------------------------------
# 3. STUFF SUMMARISATION
# WEB PAGE
# ---------------------------------

print("\n===== WEB PAGE SUMMARY (STUFF) =====")

start_time = time.perf_counter()

web_content = web_docs[0].page_content[:6000]

web_summary = summarise_chain.invoke({
    "text": web_content
})

stuff_time = time.perf_counter() - start_time

print(web_summary)

print(f"\nStuff time: {stuff_time:.2f} seconds")


# ---------------------------------
# 4. MAP-REDUCE SUMMARISATION
# PDF
# ---------------------------------

print("\n===== PDF SUMMARY (MAP-REDUCE) =====")

start_time = time.perf_counter()

pdf_summary = map_reduce_summarise(pdf_chunks)

map_reduce_time = time.perf_counter() - start_time

print(pdf_summary)

print(f"\nMap-Reduce time: {map_reduce_time:.2f} seconds")


# ---------------------------------
# 5. TIME COMPARISON
# ---------------------------------

print("\n===== TIME COMPARISON =====")

print(f"Stuff:      {stuff_time:.2f} seconds")
print(f"Map-Reduce: {map_reduce_time:.2f} seconds")
