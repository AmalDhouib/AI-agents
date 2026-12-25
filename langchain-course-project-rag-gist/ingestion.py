import os

from dotenv import load_dotenv
from pinecone import Pinecone , ServerlessSpec
from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings


load_dotenv()

if __name__ == "__main__":
    # pc =Pinecone(api_key=os.environ["PINECONE_API_KEY"])
    # index_name=os.environ["INDEX_NAME"]
    # if pc.has_index(index_name):
    #     print(f"Index '{index_name}' found, deleting ...")
    #     pc.delete_index(index_name)
    # pc.create_index(
    #     name=index_name,
    #     vector_type="dense", #or sparse
    #     dimension=1536,  # must match output_dimensionality of the Gemini embedding model
    #     metric="cosine",  # or euclidean or dotproduct
    #     spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    # )
    loader = UnstructuredLoader(
        file_path="mediumblog1.txt",
        chunking_strategy="basic",
        max_characters=1000000
    )
    document =loader.load()
    text_splitter = CharacterTextSplitter(chunk_size=1000,chunk_overlap=0)
    texts = text_splitter.split_documents(document)
    print(f"created '{len(texts)}'chunks ")
    embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    output_dimensionality=1536,
)
    PineconeVectorStore.from_documents(
    texts, embeddings, index_name=os.environ["INDEX_NAME"]
)
    print("finish")