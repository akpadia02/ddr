from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

def generate_ddr(data):
    
    with open("prompts/ddr_prompt.txt", "r") as f:
        system_prompt = f.read()

    response = client.chat.completions.create(
        model="gpt-5-3",
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": str(data)
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content