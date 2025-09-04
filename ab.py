import pyttsx3
from pypdf import PdfReader

reader = PdfReader("short_story.pdf")

page = reader.pages[11]


text = page.extract_text()

speak = pyttsx3.init()
speak.say(text)
speak.runAndWait()
