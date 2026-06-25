import keyboard


clip_text="67 "*67


def my_callback():
    print("Hotkey triggered!")
    keyboard.write(" ")
    keyboard.write(clip_text)


keyboard.add_hotkey('f6+f7', my_callback)
keyboard.wait('esc+6+7') 
