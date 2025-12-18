import gradio as gr
from task_manager import add_task, list_tasks, complete_task, delete_task
from storage import load_tasks

def show_tasks():
    tasks = load_tasks()
    if not tasks:
        return [["-", "-", "-", "-"]]
    return [[t["id"], t["title"], t["desc"], "Done" if t["done"] else "Pending"] for t in tasks]

def add(title, desc):
    if not title.strip():
        return show_tasks(), "Title cannot be empty."
    add_task(title, desc)
    return show_tasks(), "Task added."

def done(task_id):
    if not task_id.strip():
        return show_tasks(), "No ID entered."
    complete_task(task_id)
    return show_tasks(), "Completed."
    
def remove(task_id):
    if not task_id.strip():
        return show_tasks(), "No ID entered."
    delete_task(task_id)
    return show_tasks(), "Deleted."

with gr.Blocks() as app:
    gr.Markdown("# 📝 Task Tracker (Gradio)")

    table = gr.Dataframe(headers=["ID", "Title", "Desc", "Status"], value=show_tasks(), interactive=False)
    msg = gr.Textbox(interactive=False, label="Message")

    with gr.Row():
        title = gr.Textbox(label="Title")
        desc = gr.Textbox(label="Desc")
        add_btn = gr.Button("Add")

    with gr.Row():
        comp_id = gr.Textbox(label="ID to Complete")
        comp_btn = gr.Button("Complete")

    with gr.Row():
        del_id = gr.Textbox(label="ID to Delete")
        del_btn = gr.Button("Delete")

    add_btn.click(add, [title, desc], [table, msg])
    comp_btn.click(done, comp_id, [table, msg])
    del_btn.click(remove, del_id, [table, msg])

app.launch(share=True)
