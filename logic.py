import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

def analyze_and_generate(brand_name, industry, objective, details):

    try:
        client = InferenceClient(
            model="meta-llama/Meta-Llama-3-8B-Instruct",
            token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
        )

        prompt = f"""
        Brand Name: {brand_name}
        Industry: {industry}
        Campaign Objective: {objective}
        Product Details: {details}

        Task:
        1. Give a short Brand Voice Summary (3 bullet points).
        2. Generate exactly 10 tweets in different styles:
           - Engaging
           - Promotional
           - Witty
           - Informative
        """

        response = client.chat_completion(
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"