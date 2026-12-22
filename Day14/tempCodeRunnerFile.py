.chat.completions.create(
              model= os.getenv("GEMINI_MODEL"),
              messages=[
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )