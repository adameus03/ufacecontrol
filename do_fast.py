from vncdotool import api
import time

def type_text_easy(client, text, delay=0.1):
  for char in text:
      client.keyPress(char)
      time.sleep(delay)

# Connect to the VNC server
print("Connecting to VNC server...")
client = api.connect('127.0.0.1::5900')
print("Connected to VNC server")

# Open LXTerminal
client.mouseMove(15, 911)
time.sleep(0.1)
client.mousePress(1)  # 1 = Left click
time.sleep(0.1)
#client.mouseMove(70,754)
#client.mouseMove(64,772)
client.mouseMove(66,793)
time.sleep(0.5)
#client.mouseMove(260,752)
#client.mouseMove(284,772)
client.mouseMove(247,793)
time.sleep(0.5)
#client.mouseMove(254,780)
#client.mouseMove(232,816)
client.mouseMove(239,815)
time.sleep(0.2)
client.mousePress(1)

# Open firefox
time.sleep(1)
client.mouseMove(15, 911)
time.sleep(0.1)
client.mousePress(1)  # 1 = Left click
time.sleep(0.1)
#client.mouseMove(59,724)
client.mouseMove(64,772)
time.sleep(0.5)
#client.mouseMove(271,726)
client.mouseMove(284,772)
time.sleep(0.5)
#client.mouseMove(287,778)
client.mouseMove(232,816)
time.sleep(0.2)
client.mousePress(1)

# Navigate to facebook.com
time.sleep(1)
client.keyPress("f")
time.sleep(0.1)
client.keyPress("a")
time.sleep(0.1)
client.keyPress("c")
time.sleep(0.1)
client.keyPress("e")
time.sleep(0.1)
client.keyPress("b")
time.sleep(0.1)
client.keyPress("o")
time.sleep(0.1)
client.keyPress("o")
time.sleep(0.1)
client.keyPress("k")
time.sleep(0.1)
client.keyPress(".")
time.sleep(0.1)
client.keyPress("c")
time.sleep(0.1)
client.keyPress("o")
time.sleep(0.1)
client.keyPress("m")
time.sleep(0.1)
client.keyDown("enter")
time.sleep(0.3)
client.keyUp("enter")

# wait long enough for facebook to load
time.sleep(5)

# go to messages
client.mouseMove(821,132)
time.sleep(0.5)
client.mousePress(1)
time.sleep(2)
client.mouseMove(871,184)
time.sleep(1)
client.mousePress(1)

def loop():
    # go to last conversation
    time.sleep(5)
    client.mouseMove(111,378)
    time.sleep(0.5)
    client.mousePress(1)
    
    # check who's that
    time.sleep(2)
    client.mouseMove(399,209)
    time.sleep(0.5)
    client.mousePress(3)
    print("RIght pressing !!!!")
    time.sleep(4.3)
    client.mouseMove(481,375)
    time.sleep(0.4)
    client.mousePress(1)
    time.sleep(0.3)
    client.mouseMove(277,906)
    time.sleep(0.3)
    client.mousePress(1)

    time.sleep(0.3)
    type_text_easy(client, "clear")
    time.sleep(0.3)
    client.keyDown("enter")
    time.sleep(0.3)
    client.keyUp("enter")

    time.sleep(0.3)
    client.keyPress("e")
    time.sleep(0.1)
    client.keyPress("c")
    time.sleep(0.1)
    client.keyPress("h")
    time.sleep(0.1)
    client.keyPress("o")
    time.sleep(0.1)
    client.keyPress(" ")
    time.sleep(0.1)
    client.keyPress("'")
    time.sleep(0.3)
    #client.keyDown("ctrl")
    #time.sleep(0.1)
    #client.keyDown("shift")
    #time.sleep(0.1)
    #client.keyPress("v")
    #client.keyUp("shift")
    #client.keyUp("ctrl")

    client.mouseMove(378,276)
    time.sleep(0.2)
    client.mousePress(3)
    time.sleep(0.3)
    client.mouseMove(435,366)
    time.sleep(0.2)
    client.mousePress(1)

    time.sleep(0.3)
    client.keyPress("'")
    time.sleep(0.1)
    client.keyPress(" ")
    time.sleep(0.1)
    client.keyPress(">")
    time.sleep(0.1)
    client.keyPress(" ")
    time.sleep(0.1)
    client.keyPress("c")
    time.sleep(0.1)
    client.keyPress("/")
    time.sleep(0.1)
    client.keyPress("b")
    time.sleep(0.1)

    client.keyDown("enter")
    time.sleep(0.3)
    client.keyUp("enter")

    time.sleep(0.3)
    client.mouseMove(277,906)
    time.sleep(0.3)
    client.mousePress(1)
    time.sleep(0.3)
    client.keyPress("e")


    #check if that's our test user
    found=False
    with open("ubuntu_desktop_data/c/b", "r") as f:
      for line in f:
        if "000000000000000" in line:
          found = True
          break

    if found:
        print("It's them")

        #Copy chat
        time.sleep(0.5)
        client.mouseMove(357,248)
        time.sleep(0.2)
        client.mouseDown(1)
        time.sleep(0.4)
        client.mouseMove(639,850)
        time.sleep(0.4)
        client.mouseUp(1)
        time.sleep(0.3)
        client.mouseMove(357,248)
        client.mousePress(3)
        time.sleep(2)
        client.mouseMove(414,262) # copy. or we could copy all maybe?
        time.sleep(0.5)
        client.mousePress(1)
        time.sleep(0.5)

        #Save chat
        time.sleep(0.3)
        client.mouseMove(277,906)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.3)

        client.keyPress("r")
        time.sleep(0.1)
        client.keyPress("m")
        time.sleep(0.1)
        client.keyPress(" ")
        time.sleep(0.1)
        client.keyPress("c")
        time.sleep(0.1)
        client.keyPress("/")
        time.sleep(0.1)
        client.keyPress("m")
        time.sleep(0.1)
        client.keyPress("s")
        time.sleep(0.1)
        client.keyPress("g")
        time.sleep(0.1)
        client.keyDown("enter")
        client.keyUp("enter")
        time.sleep(1)

        client.keyPress("v")
        time.sleep(0.1)
        client.keyPress("i")
        time.sleep(0.1)
        client.keyPress(" ")
        time.sleep(0.1)
        client.keyPress("c")
        time.sleep(0.1)
        client.keyPress("/")
        time.sleep(0.1)
        client.keyPress("m")
        time.sleep(0.1)
        client.keyPress("s")
        time.sleep(0.1)
        client.keyPress("g")

        client.keyDown("enter")
        client.keyUp("enter")
        time.sleep(0.5)

        client.mouseMove(378,276)
        time.sleep(0.2)
        client.mousePress(3)
        time.sleep(0.3)
        client.mouseMove(435,366)
        time.sleep(0.2)
        client.mousePress(1)

        time.sleep(1)
        client.keyPress(":")
        time.sleep(0.1)
        client.keyPress("w")
        time.sleep(0.1)
        client.keyPress("q")
        time.sleep(0.1)
        client.keyDown("enter")
        client.keyUp("enter")
        print("saved")

        
        #reply
        time.sleep(0.5)
        client.mouseMove(561,851)
        time.sleep(0.4)
        client.mousePress(1)
        time.sleep(0.5)

        context = ""
        with open("ubuntu_desktop_data/c/msg", "r", encoding="utf-8") as f:
          context = f.read()

        #msg_txt = 'Hi Rg! ' + context

        #open chatgpt.com
        time.sleep(0.5)
        client.mouseMove(292,40)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.5)
        type_text_easy(client, "chatgpt.com")
        time.sleep(0.1)
        client.keyDown("enter")
        time.sleep(0.3)
        client.keyUp("enter")

        # keep being logged out
        time.sleep(1)
        client.keyPress(" ")
        time.sleep(3)
        client.mouseMove(482,624)
        time.sleep(0.4)
        client.mousePress(1)

        #type to chatgpt
        time.sleep(1)
        #type_text_easy(client, "BBased on the provided conversation context, decide whether the conversation is worth my time (I have an scientific, engineering, analytical mindset so talking about like sacred geometry, sacred numbers and other similar buiishit does waste my time). Reply with just either '{\"relevant\": true}' or '{\"relevant\": false, \"explanation\": \"<1-2 sentences>\"}' as a JSON reply. Here is the conversation context:```")
        type_text_easy(client, "   ")
        time.sleep(0.1)
        type_text_easy(client, "```")
        time.sleep(0.5)
        preambule = " "
        with open("ubuntu_desktop_data/format", "r", encoding="utf-8") as f:
          preambule = f.read()

        #client.clipboard_set(preambule)
        #client.keyDown("ctrl")
        #client.keyPress("v")
        #client.keyUp("ctrl")
        #time.sleep(0.5)
        #client.paste(preambule)

        time.sleep(0.3)
        client.mouseMove(277,906)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.3)

        type_text_easy(client, "xclip -selection clipboard < format")
        time.sleep(0.1)
        client.keyDown("enter")
        time.sleep(0.3)
        client.keyUp("enter")
        time.sleep(0.3)

        time.sleep(0.3)
        client.mouseMove(421,906)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.3)

        time.sleep(0.5)
        client.keyDown("ctrl")
        client.keyPress("v")
        client.keyUp("ctrl")
        time.sleep(0.5)

        time.sleep(0.1)
        type_text_easy(client, "```")

        time.sleep(0.1)  
        #type_text_easy(client, context)
        #time.sleep(0.1)


        time.sleep(0.3)
        client.mouseMove(277,906)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.3)

        type_text_easy(client, "xclip -selection clipboard < c/msg")
        time.sleep(0.1)
        client.keyDown("enter")
        time.sleep(0.3)
        client.keyUp("enter")
        time.sleep(0.3)

        time.sleep(0.3)
        client.mouseMove(421,906)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.3)


        time.sleep(0.5)
        client.keyDown("ctrl")
        client.keyPress("v")
        client.keyUp("ctrl")
        time.sleep(0.5)

        type_text_easy(client, "```")
        time.sleep(0.1)                         
        client.keyDown("enter")                 
        time.sleep(0.3)                         
        client.keyUp("enter") 

        #wait for chatgpt analysis
        time.sleep(10)

        client.mouseMove(478,720)
        time.sleep(0.4)
        client.mousePress(1)

        #copy chatgpt reply
        time.sleep(0.5)
        client.mouseMove(744,493)
        time.sleep(0.4)
        client.mousePress(1)


        #go back to facebook
        time.sleep(0.4)
        client.mouseMove(140,41)
        time.sleep(0.3)
        client.mousePress(1)
        time.sleep(0.5)

        #type_text_easy(client, msg_txt)
        type_text_easy(client, "[auto] Classification result: ")
        time.sleep(0.5)
        client.keyDown("ctrl")
        client.keyPress("v")
        client.keyUp("ctrl")
        time.sleep(0.5)
        client.keyDown("enter")
        client.keyUp("enter")

        # send a like
        #time.sleep(0.5)
        #client.mouseMove(915,851)
        #time.sleep(0.5)
        #client.mousePress(1)
        #time.sleep(0.5)

        #close chatgpt.com tab
        time.sleep(0.5)
        client.mouseMove(480,42)
        time.sleep(0.4)
        client.mousePress(1)
        time.sleep(0.3)
    else:
        print("It's NOT them")

    # # Move mouse to (300, 400) and right-click
    # client.mouseMove(300, 400)
    # client.mousePress(3)  # 3 = Right click

    # # Scroll down
    # client.mouseScroll(1)

    # # Type "Hello, world!"
    #client.keyPress("H")
    #client.keyPress("e")
    # client.keyPress("l")
    # client.keyPress("l")
    # client.keyPress("o")
    # client.keyPress(",")
    # client.keyPress("space")
    # client.keyPress("w")
    #client.keyPress("o")
    #client.keyPress("r")
    #client.keyDown('enter')
    #client.keyUp('enter')
    # client.keyPress("l")
    # client.keyPress("d")
    # client.keyPress("!")

while True:
    loop()
print("Closing connection to VNC server")
# Close connection
client.disconnect()
print("VNC server connection terminated")
exit()
