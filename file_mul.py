import os
import shutil
from datetime import datetime

for i in range(ord('A'), ord('Z') + 1):
    letter = chr(i)
    os.makedirs(letter, exist_ok=True)
    
    for j in range(10):
        subfolder = f"{letter}{j}"
        path = os.path.join(letter, subfolder)
        os.makedirs(path, exist_ok=True)

        created_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        txt_file = os.path.join(path, f"{subfolder}.txt")
        json_file = os.path.join(path, f"{subfolder}.json")
        html_file = os.path.join(path, f"{subfolder}.html")

       
        with open(txt_file, "w") as f:
            f.write(f"Created at: {created_time}\n")

        with open(json_file, "w") as f:
            f.write(f'{{"created_at": "{created_time}"}}')

        with open(html_file, "w") as f:
            f.write(f"<p>Created at: {created_time}</p>")

        txt_dir = os.path.join(path, "txt")
        json_dir = os.path.join(path, "json")
        html_dir = os.path.join(path, "html")

        os.makedirs(txt_dir, exist_ok=True)
        os.makedirs(json_dir, exist_ok=True)
        os.makedirs(html_dir, exist_ok=True)

        moved_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        new_txt = os.path.join(txt_dir, f"{subfolder}.txt")
        new_json = os.path.join(json_dir, f"{subfolder}.json")
        new_html = os.path.join(html_dir, f"{subfolder}.html")

        shutil.move(txt_file, new_txt)
        shutil.move(json_file, new_json)
        shutil.move(html_file, new_html)

        with open(new_txt, "a") as f:
            f.write(f'\n{{"moved_at": "{moved_time}"}}')


        with open(new_json, "a") as f:
            f.write(f'\n{{"moved_at": "{moved_time}"}}')

        with open(new_html, "a") as f:
            f.write(f'\n{{"moved_at": "{moved_time}"}}')
