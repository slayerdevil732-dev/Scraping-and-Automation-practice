import webbrowser
import pyperclip
import requests

webbrowser.open('https://automatetheboringstuff.com/files/rj.txt')
info_copied=pyperclip.paste()
print(info_copied)

#Pull info from a webpage with get
response=requests.get('https://automatetheboringstuff.com/files/rj.txt')


print(response.status_code== requests.codes.ok)


try:
    response = requests.get("https://www.google.com/blahblahbalhdoesnotexts")

    response.raise_for_status()
except Exception as e:
    print(f"There was a problem: {e}")

"""
Writing to a file chunk by chunk

"wb" = write binary: the file takes bytes, not strings.
So files always store info in bytes
When info is received from a webpage with response.text, it is encoded from byte to str, using a guessed encoding
So that well it can be used in python for any type of work, but this can cause some characters to change, as compared to the original
and now using with open() to write to a file converts it from str to byte, so the wrong characters get stored or an encoding errror happens

HOWEVER, writing to the file as wb, with response.content, allows the bytes to be directly stored into the file being saved
Without any type of encoding, so all that is originally there is written to in the file
"""

with open("RomeoAndJuliet.txt", "wb") as file:
    for chunk in response.iter_content(100000): #How many bytes should be written per second(Useful for large size of vids/pics to be stored bit by bit)
        file.write(chunk)


# Don't use regex to find elements in HTML: the same HTML can be written many ways
#That is a regular expression and a particular format in extracting info from a site, any small change can break the web script


