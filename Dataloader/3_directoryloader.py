from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    "./books", 
    glob="**/*.pdf", 
    loader_cls=PyPDFLoader, show_progress=True)


docs = loader.load_and_split()

print(len(docs))

print(docs[325].page_content)

print(docs[325].metadata)