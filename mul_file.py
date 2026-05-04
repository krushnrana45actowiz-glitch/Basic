import os
from datetime import datetime

for i in range(ord('A'),ord('Z')+1):
    letter=chr(i)
    os.makedirs(letter,exist_ok=True)

    for j in range(10):
        subfolder=f"{letter}{j}"
        path=os.path.join(letter,subfolder)
        os.makedirs(path,exist_ok=True)

        now=datetime.now()
        date_str=now.strftime(("%Y-%m-%d %H:%M:%S"))

        txt_dir = os.path.join(path, "txt")
        json_dir = os.path.join(path, "json")
        html_dir = os.path.join(path, "html")

        os.makedirs(txt_dir, exist_ok=True)
        os.makedirs(json_dir, exist_ok=True)
        os.makedirs(html_dir, exist_ok=True)


        txt_file = os.path.join(txt_dir, f"{subfolder}.txt")
        json_file = os.path.join(json_dir, f"{subfolder}.json")
        html_file = os.path.join(html_dir, f"{subfolder}.html")

        with open(txt_file, "w") as f:
            f.write(f"txt File is created at:{date_str}")

        with open(json_file, "w") as f:
            f.write(f"json File is created at:{date_str}")

        with open(html_file, "w") as f:
            f.write(f"html File is created at:{date_str}")
