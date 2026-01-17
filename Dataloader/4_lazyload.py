from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    "./books", 
    glob="**/*.pdf", 
    loader_cls=PyPDFLoader, show_progress=True)


docs = loader.lazy_load()
for documents in docs:
    print(documents.metadata)