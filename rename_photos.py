import os

print("Files in photos folder:")
files = os.listdir("photos")
for f in files:
    print(f)
