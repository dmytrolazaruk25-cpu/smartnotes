from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,Qwidget,QPushButton,QLabel,QLineEdit,QTextEdit,QListWidget,QInputDialog,QHBoxLayout,QVBoxLayout,QFormLayout

import json

app = QApplication()

note = {
    "Ласкаво просимо!": {
        "текст":"Найкращий додаток для нотаток",
        "теги":["інструкція","привітання"]
    }
}
with open("notes_data.json","w")as file:
    json.dump(note,file)


notes_win = Qwidget()
notes_win.setWindowTitle("Smart Notes")#Назва програми
notes_win.resize(900,600)#Розмір програми

#Список нотаток
list_notes = QListWidget()
list_notes_label = QLabel("Список нотаток")

#Кпопки для списку нотаток
button_notes_create = QPushButton("Створити Нотатку")
button_notes_delete = QPushButton("Видалити Нотатку")
button_notes_save = QPushButton("Зберегти нотатку")

#Теги
list_tags_label = QLabel("Список тегів")
list_tags = QListWidget()
field_tag = QLineEdit("")
field_tag.placeholderText("Введіть тег...")
field_text = QTextEdit()
button_tag_create = QPushButton("Додати тег")
button_tag_delete = QPushButton("Видалити тег")
button_tag_search = QPushButton("Шукати нотатку за тегом")

# 4 - Лейаути (загальний + сама нотатка)
layout_notes = QHBoxLayout()

col_1 = QVBoxLayout()
col_1.addWidget(field_text)

# Віджет для списку нотаток
col_2 = QVBoxLayout()
col_2.addWidget(list_notes_label)
col_2.addWidget(list_notes)

# Кнопки для списку нотаток
row_1 = QHBoxLayout()
row_1.addWidget(button_notes_create)
row_1.addWidget(button_notes_delete)

col_2.addWidget(row_1)
col_2.addWidget(button_notes_save)

# Віджет для тегів
col_2.addWidget(list_tags_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)

# Лейаут для кнопок тегів
row_2 = QHBoxLayout()
row_2.addWidget(button_tag_create)
row_2.addWidget(button_tag_delete)

col_2.addWidget(row_2)
col_2.addWidget(button_tag_search)


#Zmina rozmeriv layautu
layout_notes.addLayout(col_1,stretch = 2)
layout_notes.addLayout(col_2,stretch = 1)
notes_win.setLayout(layout_notes)

def show_note():
    key = list_notes.selectedItems()[0].text()
    print(key)
    field_text.setText(note[key]["текст"])
    list_tags.clear()
    list_tags.addItems(note[key]["теги"])

list_notes.itemClicked.connect(show_note)

notes_win.show()

with open("notes_data.json","r") as file:
          note = json.load(file)
list_notes.addItems(note)

app.exec_()

