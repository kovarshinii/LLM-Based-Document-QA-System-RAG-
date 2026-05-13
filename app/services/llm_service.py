import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


API_KEY = os.getenv("OPENROUTER_API_KEY")


client = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=API_KEY
)


def generate_answer(context, question):

    try:

        prompt = f"""
        Answer the question using the context below.

        Context:
        {context}

        Question:
        {question}
        """

        completion = client.chat.completions.create(

            model="openai/gpt-3.5-turbo",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]

        )

        return completion.choices[0].message.content

    except Exception as e:

        return str(e)