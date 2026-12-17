def add_task_to_file(file_path):

    new_task = "Celebrate small wins with a cookie."

    with open(file_path, "a+", encoding="utf-8") as f:
        f.seek(0)
        contents = f.read()
        if contents and not contents.endswith("\n"):
            f.write("\n")
        f.write(new_task + "\n")

add_task_to_file(r"todo.txt")