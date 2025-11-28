import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

def add_task(description):
    tasks = load_tasks()
    tasks.append({"description": description, "done": False})
    save_tasks(tasks)
    print("任务已添加 ✅")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("暂无任务。")
        return
    for idx, task in enumerate(tasks):
        status = "✔️" if task["done"] else "❌"
        print(f"{idx + 1}. {status} {task['description']}")

def mark_done(index):
    tasks = load_tasks()
    if 0 < index <= len(tasks):
        tasks[index-1]["done"] = True
        save_tasks(tasks)
        print("已标记为完成！")
    else:
        print("任务序号不存在。")

def delete_task(index):
    tasks = load_tasks()
    if 0 < index <= len(tasks):
        tasks.pop(index-1)
        save_tasks(tasks)
        print("任务已删除。")
    else:
        print("任务序号不存在。")

def main():
    while True:
        print("\n==== 简易Todo任务管理器 ====")
        print("1. 查看任务")
        print("2. 添加任务")
        print("3. 标记任务为完成")
        print("4. 删除任务")
        print("0. 退出")
        choice = input("请选择：").strip()
        if choice == "1":
            list_tasks()
        elif choice == "2":
            desc = input("请输入任务描述：").strip()
            if desc:
                add_task(desc)
            else:
                print("描述不能为空。")
        elif choice == "3":
            list_tasks()
            idx = input("请输入要完成的任务序号：")
            if idx.isdigit():
                mark_done(int(idx))
            else:
                print("请输入有效数字。")
        elif choice == "4":
            list_tasks()
            idx = input("请输入要删除的任务序号：")
            if idx.isdigit():
                delete_task(int(idx))
            else:
                print("请输入有效数字。")
        elif choice == "0":
            print("再见！")
            break
        else:
            print("请选择正确的操作。")

if __name__ == "__main__":
    main()
