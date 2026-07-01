import os

import time

from groq import Groq

from dotenv import load_dotenv



load_dotenv()



client = Groq(api_key=os.getenv("GROQ_API_KEY"))



def summarize_chunk(chunk):

    for attempt in range(3):

        try:

            time.sleep(2)

            response = client.chat.completions.create(

                model="llama-3.3-70b-versatile",

                temperature=0.3,

                max_tokens=500,

                messages=[

                    {"role": "system", "content": "You are a professional summarizer. Keep concise."},

                    {"role": "user", "content": f"Summarize:\n\n{chunk}"}

                ]

            )

            return response.choices[0].message.content

        except Exception as e:

            print(f"[Groq ERROR] attempt {attempt+1}: {e}")

            if attempt == 2:

                return f"Error: {str(e)}"

            time.sleep(5)

    return ""