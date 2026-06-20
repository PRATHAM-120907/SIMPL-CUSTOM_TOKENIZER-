import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey There ! My name is Pratham"

token = enc.encode(text)

print(token)


decoder = enc.decode([25216, 3274, 1073, 3673, 1308, 382, 2284, 94125])

print(decoder)
