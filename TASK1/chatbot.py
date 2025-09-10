import re
from datetime import datetime, date

class RuleBasedChatbot:
    def __init__(self):
        
        self.rules = [
            (r"\b(hi|hello|hey)\b", "Hello! How can I help you today?"),
            (r"\bhow are you\b", "I'm just a program, but I'm doing great! How about you?"),
            (r"\byour name\b", "I'm CodSoft Bot, your friendly assistant "),
            (r"\bwho built you\b", "I was created by Samridhi"),
            (r"\btime\b", self.get_time),   
            (r"\bdate\b", self.get_date),   
            (r"\bcodsoft\b", "CodSoft is an IT services and internship provider helping students learn by doing projects."),
        ]

   
    def get_time(self):
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}"

  
    def get_date(self):
        return f"Today's date is {date.today()}"

    def get_response(self, user_input: str) -> str:
        text = user_input.lower().strip()

        for pattern, reply in self.rules:
            if re.search(pattern, text):
               
                return reply() if callable(reply) else reply

        return "Sorry, I didn’t understand that. Can you rephrase?"

    def start(self):
        print("CodSoft Bot: Hello! Type 'bye' to exit.")
        while True:
            user = input("You: ").strip()
            if user.lower() == "bye":
                print("CodSoft Bot: Goodbye! Have a great day ")
                break
            print("🤖 CodSoft Bot:", self.get_response(user))



if __name__ == "__main__":
    bot = RuleBasedChatbot()
    bot.start()
