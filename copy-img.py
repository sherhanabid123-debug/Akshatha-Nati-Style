import shutil
import os
brain = "/Users/sherhanabid/.gemini/antigravity/brain/05d7ec61-b5d8-4c42-8ca4-838b44e4721b"
dest = "/Users/sherhanabid/Documents/Antigraity Projects/Akshatha Nati Style/images"
try:
    shutil.copy(os.path.join(brain, "media__1774167907206.jpg"), os.path.join(dest, "full-menu.jpg"))
    print("Full menu image copied successfully.")
except Exception as e:
    print(f"Error copying files: {e}")
