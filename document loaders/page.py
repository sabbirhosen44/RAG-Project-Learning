from langchain_community.document_loaders import WebBaseLoader

url = ("https://frontend-mind.com/closures-in-javascript-and-typescript-explained-simply?utm_source=hashnode&utm_medium=feed")

data = WebBaseLoader(url)

docs = data.load()

print(docs[0].page_content)