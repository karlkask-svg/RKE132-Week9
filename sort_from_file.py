def sort_data_alph(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data_from_file = sorted(line.strip() for line in f)

    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(f"{element}\n" for element in data_from_file)

    return data_from_file

data = sort_data_alph(r"todo.txt")



