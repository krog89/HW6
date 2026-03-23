import os
text_1 = "I learn Python"
text_2 = "Working with files are interesting"
os.mkdir("school")
file = open("school/lesson.txt", "r", encoding="utf-8")
file.write(f"{text_1:^50s}\n{text_2:^50s}")
print("Файл створено!")