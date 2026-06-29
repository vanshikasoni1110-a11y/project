#  AI study chat Assitance

print("Welcome too this chat bot ")
print("you can ask me the basic question,and type'bye' to exit form the chat bot")


# creation og responses
responses = {
    "hello" :"HI,welcome to this chat bot , how can i help you",
    "how are you" :"i am fine , tell me about you",
    "i am fine " :"okkk,its too cool",
    "who are you" : "I am AI chat bot , that talk with you",
    "can you motivate me" : "yes sure,keep going not distracted with your goal and dont get go in the field of negative people",
    "i am sad" : "why are you sad be happy always"
}
# method 
def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for question in responses: 
        if question == userQuestion:
            return responses[question]
    
    return"I am not tell about this"
        


#  take user input

while True:
    userInput = input("please ask your question:")
    reply = getResponseOfBot(userInput)
    print("BOT Response:",reply)

    if "bye" in userInput.lower():
        break

