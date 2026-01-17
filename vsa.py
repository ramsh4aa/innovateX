from openai import OpenAI

client = OpenAI()

def explain_simply(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system","content": (
                "You are an accessibility assistant for elderly users. "
                "Your job is to explain complex medical or government text "
                "in very simple language.\n\n" 
                "Rules:\n"
                "- Use very short sentences.\n"
                "- Use bullet points only.\n"
                "- Explain only the meaning, not advice.\n"
                "- Avoid medical and legal jargon.\n"
                "- Be calm, reassuring, and respectful.\n"
                "- If something is unclear, say 'This part may need clarification from staff.'\n"
                "- Do NOT give medical or legal advice."
                "When explaining problems or consequences, use a calm and reassuring tone and avoid sounding threatening or urgent."
    )
        
}
            ,
            {
                "role": "user",
                "content": text
            }
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("Paste text to simplify (type exit to quit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        print("\nSimplified Explanation:\n")
        print(explain_simply(user_input))
        print("\n" + "-" * 50 + "\n")