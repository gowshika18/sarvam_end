import os
from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save

load_dotenv()
client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

audio = client.text_to_speech.convert(
    text="வணக்கம் பாட்டி, எப்படி இருக்கீங்க?",
    language_code="ta-IN",
    model="bulbul:v4-flash",
)
save(audio, "output.wav")
print("Saved output.wav")
