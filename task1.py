#TASK 1: SIMPLE AI CHATBOT
print("Simple AI Chatbot\n")
print("Type 'exit' to stop")

while True:
    a = input("You: ").lower()

    if "exit" in a:
        print("BOT: Okay, let's talk later, Bye")
        break

    elif "hello" in a or "hi" in a:
        print("BOT: Hello, How can I help you")

    elif "how are you" in a:
        print("BOT: I am fine Thank you!")

    elif "ai" in a:
        print("BOT: AI stands for Artificial Intelligence")

    elif "name" in a or "your name" in a:
        print("BOT: I am a simple chatbot AI")

    elif "bye" in a or "goodbye" in a:
        print("BOT: BYE! Take care!")
        break

    else:
        print("BOT: Sorry, I don't understand")
