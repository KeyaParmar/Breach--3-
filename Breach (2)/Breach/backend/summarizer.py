from transformers import pipeline

summarizer = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=60,
    do_sample=False
)

def summarize_text(text):

    prompt = "Summarize this meeting: " + text

    result = summarizer(prompt)

    return result[0]["generated_text"]