from openai import OpenAI

# 🔑 Add your OpenAI API key here
client = OpenAI(api_key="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")

def analyze_log(log_text):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You analyze machine logs and detect maintenance issues."},
            {"role": "user", "content": log_text}
        ]
    )

    return response.choices[0].message.content
