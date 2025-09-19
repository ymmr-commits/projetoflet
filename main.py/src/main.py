import flet as ft

class Task(ft.Row):
    def __init__(self, task_name, task_status_change, task_delete):
        super().__init__()
        self.completed = False
        self.task_name = task_name
        self.task_status_change = task_status_change
        self.task_delete = task_delete

        self.checkbox = ft.Checkbox(label=self.task_name, value=False, on_change=self.status_changed)

        self.delete_btn = ft.TextButton(
        text="X", #representa um botão de remover
        on_click=self.delete_clicked,
        style=ft.ButtonStyle(color=ft.Colors.RED),
        tooltip="Remover tarefa"
)

        self.controls = [self.checkbox, self.delete_btn]
        self.expand = True
        self.alignment = ft.MainAxisAlignment.SPACE_BETWEEN

    def status_changed(self, e):
        self.completed = self.checkbox.value
        self.task_status_change(self)

    def delete_clicked(self, e):
        self.task_delete(self)


class TodoApp(ft.Column):
    def __init__(self):
        super().__init__()
        self.new_task = ft.TextField(
            hint_text="Digite uma nova tarefa...", #Linha de Entrada (Row)
            expand=True,
            on_submit=self.add_task
        )
        self.tasks = ft.Column()

        self.filter = ft.Tabs( #Barra de Filtros (Row)
            selected_index=0,
            on_change=self.filter_changed,
            tabs=[
                ft.Tab(text="Todas"),
                ft.Tab(text="Ativas"),
                ft.Tab(text="Concluídas")
            ],
            expand=True
        )

        self.items_left = ft.Text("0 tarefas restantes")

        self.controls = [
            ft.Text("Minha Lista de Tarefas (SPA)", size=24, weight="bold"),
            ft.Row([self.new_task, ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=self.add_task)]),
            ft.Divider(),
            self.tasks,
            ft.Divider(),
            ft.Row([self.filter, self.items_left], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        ]
        self.width = 600

    def add_task(self, e):
        if self.new_task.value.strip():
            task = Task(self.new_task.value.strip(), self.task_status_change, self.task_delete)
            self.tasks.controls.append(task)
            self.new_task.value = ""
            self.new_task.focus()
            self.update()

    def task_status_change(self, task):
        self.update()

    def task_delete(self, task):
        self.tasks.controls.remove(task)
        self.update()

    def filter_changed(self, e):
        self.update()

    def before_update(self):
        status = self.filter.tabs[self.filter.selected_index].text
        count = 0
        for task in self.tasks.controls:
            task.visible = (
                status == "Todas"
                or (status == "Ativas" and not task.completed)
                or (status == "Concluídas" and task.completed)
            )
            if not task.completed:
                count += 1
        self.items_left.value = f"{count} tarefa(s) restante(s)"


def main(page: ft.Page):
    page.title = "Minha Lista de Tarefas (SPA)"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ADAPTIVE
    page.add(TodoApp())

ft.app(main)
