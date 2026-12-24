# [1] .ENCAPSULATION
class AIaccount:
    def __init__(self,username,api_key):
        self.username = username
        self.__api_key = api_key
    def marks_data(self):
        return f"key :{self.__api_key[:4]}*****"
user = AIaccount("AYAZ","AI-PIJSGECVDHYWW")
print(user.username)
print(user.marks_data())

# [2]INHERITANCE

class bot:
    def __init__(self,name):
        self.name = name
    def say_hi(self):
        return f"Hello , i am {self.name}"
class pdf_bot(bot):
    def __init__(self, name,pdf_read):
        super().__init__(name)
        self.pdf_raed = pdf_read
    def read_pdf(self):
        return f"{self.name} read  {self.pdf_raed}"
ai = pdf_bot("StudyBot","AI_ENGENEER.PDF")

print(ai.say_hi())
TimeoutError(ai)
print(ai.read_pdf())

# [3]polymorphisam
class openaimodel:
    def reply(self,text):
        return f"[OPENAI]: {text} ANSWER IS READY ."
class geminiaimodel:
    def reply(self,text):
        return f"[GEMINI] : {text} I give an ans after think"
a1=openaimodel()
a2=geminiaimodel()

print(a1.reply("Hello Bro"))


print(a2.reply("Hello Bro"))

# [4] abstraion
from abc import ABC , abstractmethod 
class payment:
    @abstractmethod
    def pay(self,amount):
        pass
class UPI(payment):
    def pay(self,amount):
        return f"Cheked UPI ID .......Paid {amount} VIA UPI"
class card(payment):
    def pay(slef,amount):
        return f"Checked OTP........Paid {amount} VIA CARD"
p=UPI()
p1=card()

print(p.pay(5000))
print(p1.pay(8643))



