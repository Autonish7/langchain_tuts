from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')
docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)

# https://python.langchain.com/docs/concepts/document_loaders/
# Simple clean PDF --> use PyPDFLoader
# PDFs with tables/columns --> PDFPlumberLoader
# Scanned/Image PDF --> UnstructuredPDFLoader or AmazonTextractPDFLoader
# Need layout and image data --> PyMuPDFLoader
# Want best structure extraction --> UnstructuredPDFLoader