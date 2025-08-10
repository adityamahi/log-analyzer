from langchain.chat_models import ChatOpenAI

def summarize_logs(log_chunk):
    model = ChatOpenAI(temperature=0)
    text = "\n".join([log['raw'] for log in log_chunk])
    prompt = f"""
    Summarize the following log chunk:
    {text}
    """
    summary = model.predict(prompt)
    return summary