import pyttsx3 # type: ignore

voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate',130)
voz.setProperty('volume',2)
voz.setProperty('voice',voces[0].id)
voz.say("holi florecitas")
voz.runAndWait()
