def number_the_tasks(file_path):

    data_from_file = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            data_from_file.append(line.strip())

    numbered_todo_list = []
    number = 1

    for element in data_from_file:
        numbered_line = f"{number}. {element}"
        numbered_todo_list.append(numbered_line)
        number += 1 #number = number + 1

    with open(file_path, "w", encoding="utf-8") as f:
            f.writelines(f"{element}\n" for element in numbered_todo_list)

    print(numbered_todo_list)

number_the_tasks(r"todo.txt")

