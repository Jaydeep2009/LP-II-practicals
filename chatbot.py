from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

bot = ChatBot(
    'CustomerBot',
    read_only = False,
    logic_adapters=[
        'chatterbot.logic.BestMatch'
    ]
)

trainer = ListTrainer(bot)

trainer.train([
    "Hi",
    "Hello! How can I help you?",
    "What products do you sell?",
    "We sell electronics, clothes, and accessories.",
    "How can I return a product?",
    "You can return within 7 days with receipt.",
    "What about order status?",
    "Please provide your order ID.",
    "Bye",
    "Thank you! Have a great day."
])

print("Chatbot is ready! type bye to exit")

while True:
    userInput = input("You: ")
    
    if(userInput.lower()=="bye"):
        print("Bot: Bye , see you soon!")
        break
    
    response= bot.get_response(userInput)
    print("Bot: ",response)