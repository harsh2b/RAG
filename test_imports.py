
try:
    import langchain
    print(f"Langchain version: {langchain.__version__}")
    from langchain.chains import create_history_aware_retriever
    print("Successfully imported create_history_aware_retriever")
except ImportError as e:
    print(f"ImportError: {e}")
except Exception as e:
    print(f"Error: {e}")
