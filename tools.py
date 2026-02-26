
from langchain_community.document_loaders import PyPDFLoader
class FinancialDocumentTool:
    @staticmethod
    def read_data_tool(path:str):
        docs=PyPDFLoader(path).load()
        return "\n".join([d.page_content for d in docs])
