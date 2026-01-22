
def ChatBot():
  print ("Hello! I am your basic chat bot! Type 'bye' to exist.")

while True:
  user_input = input("You:").lower()
  if user_input == "hello" or user_input == "hi":
    print ("ChatBot: Hello!, how can i help you?")
  elif user_input == "how are you?":
    print ("ChatBot: I am fine, thank you!")
  elif user_input == "bye" or user_input == "exit":
    print ("ChatBot: Goodbye!, have a nice day!")
    break
  else:
    print ("ChatBot: I am sorry, i don't understand.")

if __name__ == "__main__":
    ChatBot()
