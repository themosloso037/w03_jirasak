# Insert List
todo_list = []

todo_list.append("ทำการบ้าน")
todo_list.append("อ่านหนังสือ")
todo_list.append("ทำโจทย์")

print(todo_list)
more_tasks = ["ออกกำลังกาย", "ทำอาหาร", "ดูหนัง"]
todo_list.extend(more_tasks)
print(todo_list)