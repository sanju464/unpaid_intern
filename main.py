
from dotenv import load_dotenv
load_dotenv()
from google import genai
from tools import read_file

note = read_file("/home/sanju/harness/notes.txt")
print(f"Note: {note}")

client = genai.Client()

history = []

def convo(message_text):

    # 1. Add user messages to history 
    history.append({
        "type": "user_input",
        "content": [
            {"type": "text", "text": message_text}
        ]
    })

    # 2. create the first api call/interaction with model and sents history which includes the message
    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        store=False,
        input=history
    )

    # 3. add the ai in between/thinking steps to history
    for step in interaction.steps:
        history.append(step.model_dump())

    # print response
    print(f"AI: {interaction.output_text}")


#loop that alllows continous communication with model and agent loop calls "convo " which has api calls and other stuff 
while True:
    message_text = input("You: ")

    if message_text.lower() == "exit":
        break

    convo(message_text)
    #return history type at every index/node
    for i,his in enumerate(history):
        print(f"History{i}:{his['type']}")




