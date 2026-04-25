import json
import tkinter as tk
import tkinter.ttk as ttk
import os



def resource_path(relative_path):
    """寻找路径"""
    base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


json_path = resource_path("tt.json")
with open(json_path, encoding='utf-8') as json_file:
    students = json.load(json_file)

root = tk.Tk()
root.title("学生管理系统")
root.geometry('1100x800')
root.resizable(False, False)

reminds = tk.Label(root, text='添加成功！')

reminds_fail = tk.Label(root, text='操作失败')

title = tk.Label(root, text='学生管理系统')
title.pack()

id_title = tk.Label(root, text='ID查询')
id_title.place(x=100, y=30)

h1 = tk.Label(root, text='全部学生')
h1.place(x=100, y=80)

add_title = tk.Label(root, text='添加学生')
add_title.place(x=550, y=70)

bg = ttk.Style()
bg.configure('Custom.TFrame', background='light gray')
bgframe = ttk.Frame(root, style='Custom.TFrame', width=300, height=300)
bgframe.place(x=500, y=100, relwidth=0.3, relheight=0.45)

l1 = tk.Label(root, text="姓名")
l1.place(x=550, y=100)

l2 = tk.Label(root, text="年龄")
l2.place(x=550, y=150)

l3 = tk.Label(root, text="年级")
l3.place(x=550, y=200)

l4 = tk.Label(root, text="班级")
l4.place(x=550, y=250)

l5 = tk.Label(root, text="分数")
l5.place(x=550, y=300)

l6 = tk.Label(root, text="id")
l6.place(x=550, y=350)

c1 = tk.Label(root, text="转至")
c1.place(x=850, y=75)


def students_find(goal):
    for _student in students:
        if _student['id'] == goal:
            reminds_success = tk.Label(root, text=f'学生信息：{_student}')
            reminds_success.pack()
            print(2)
            return _student

        else:
            pass
    reminds_fail.pack()
    return None


def saving():
    students_name = students_name_var.get()
    students_age = students_age_var.get()
    students_grade = students_grade_var.get()
    students_class = students_class_var.get()
    students_score = students_score_var.get()
    students_id = students_id_var.get()
    data = {"名字": students_name, "年龄": students_age, "年级": students_grade,
            "班级": students_class, "分数": students_score, "id": students_id}
    return data


def students_add(data):
    global students
    print(data)
    students.append(data)
    global lists
    lists.insert(tk.END, data)
    return students


def students_del(goal):
    global students
    for _student in students:

        if _student['id'] == goal:
            i = students.index(_student)
            students.pop(i)
            lists.delete(i)
            print(students)

        else:
            pass

    return None


def tests1(goal):
    global students
    for _student in students:

        if _student['id'] == goal:
            i = students.index(_student)
            x = students[i]['分数']
            students[i].update({'分数': x + 1})
            lists.delete(i)
            lists.insert(i, students[i])
            print(students)

        else:
            pass
    return None


def tests2(goal):
    for _student in students:

        if _student['id'] == goal:
            i = students.index(_student)
            x = students[i]['分数']
            students[i].update({'分数': x - 1})
            lists.delete(i)
            lists.insert(i, students[i])
            print(students)

        else:
            pass
    return None


def class_change(goal):
    global students
    for _student in students:

        if _student['id'] == goal:
            i = students.index(_student)
            new_class = students_change_class_var.get()
            students[i].update({'班级': new_class})
            reminds.place(x=890, y=220)
            lists.delete(i)
            lists.insert(i, students[i])
            return students
        else:
            pass
    reminds_fail.place(x=890, y=200)
    return None


def id_save():
    goals = goal_var.get()
    return goals


def test():
    return id_save()


# noinspection PyShadowingNames
def save():
    with open(json_path, 'w', encoding='utf-8') as json_file:
        json_file.write(json.dumps(students, ensure_ascii=False, indent=2))
        return 0


lists = tk.Listbox(root, width=60, height=20, listvariable=students)
for student in students:
    lists.insert(tk.END, student)
(lists.place(x=100, y=100))
goal_var = tk.IntVar()
input1 = tk.Spinbox(root, textvariable=goal_var, from_=0, to=100000000)
input1.place(x=100, y=50)

search_bottom = tk.Button(root, text='查询')
search_bottom.bind("<Button-1>", lambda e: students_find(id_save()))
search_bottom.place(x=300, y=50)

students_name_var = tk.StringVar()
students_age_var = tk.IntVar()
students_grade_var = tk.IntVar()
students_class_var = tk.IntVar()
students_score_var = tk.IntVar()
students_id_var = tk.IntVar()
students_change_class_var = tk.IntVar()

name_input = tk.Entry(root, textvariable=students_name_var)
name_input.place(x=600, y=100)

age_input = tk.Spinbox(root, textvariable=students_age_var, from_=0, to=150)
age_input.place(x=600, y=150)

grade_input = tk.Spinbox(root, textvariable=students_grade_var, from_=0, to=10000)
grade_input.place(x=600, y=200)

class_input = tk.Spinbox(root, textvariable=students_class_var, from_=1, to=20)
class_input.place(x=600, y=250)

score_input = tk.Spinbox(root, textvariable=students_score_var, from_=-1000, to=10000)
score_input.place(x=600, y=300)

id_input = tk.Spinbox(root, textvariable=students_id_var, from_=0, to=1000000000)
id_input.place(x=600, y=350)

ok_button = tk.Button(root, text="确认")
ok_button.place(x=600, y=400)

ok_button.bind("<Button-1>", lambda e: students_add(saving()))
ok_button.place(x=600, y=500)

save_button = tk.Button(root, text="保存")
save_button.place(x=500, y=750)
save_button.bind("<Button-1>", lambda e: save())

tests1_button = tk.Button(root, text="分数测验：合格")
tests1_button.bind("<Button-1>", lambda e: tests1(test()))
tests1_button.place(x=340, y=50)

tests2_button = tk.Button(root, text="分数测验：不合格")
tests2_button.bind("<Button-1>", lambda e: tests2(test()))
tests2_button.place(x=440, y=50)

delete_button = tk.Button(root, text="删除学生")
delete_button.bind("<Button-1>", lambda e: students_del(test()))
delete_button.place(x=100, y=470)

class_change_spinbox = tk.Spinbox(root, textvariable=students_change_class_var, from_=0, to=100)
class_change_spinbox.place(x=850, y=150)

class_change_button = tk.Button(root, text="转班")
class_change_button.bind("<Button-1>", lambda e: class_change(test()))
class_change_button.place(x=890, y=180)
lists.update()

root.mainloop()
