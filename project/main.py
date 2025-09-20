from src import greedy_bin_packing
from src.fileMake import write_information
import flet as ft

def main(page: ft.Page):
    page.title = "Оптимальный раскрой"
    page.scroll = "auto"
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.YELLOW)

    input_pairs = []
    input_fields_column = ft.Column(spacing=10)




    page.table_container = ft.Container(
        content=ft.Column(),
    )

    material_form_input = ft.TextField(label="длина", autofocus=True, col={"md": 4})

    def add_input_pair():
        for li, ci in input_pairs:
            li.autofocus = False

        len_input = ft.TextField(label="длина", autofocus=True, col={"md": 6})
        count_input = ft.TextField(label="количество", col={"md": 6})

        def on_len_submit(e):
            count_input.focus()
            page.update()

        def on_count_submit(e):
            add_input_pair()
            page.update()

        len_input.on_submit = on_len_submit
        count_input.on_submit = on_count_submit

        row = ft.Row([len_input, count_input], spacing=10, alignment=ft.MainAxisAlignment.START)
        input_fields_column.controls.append(row)
        input_pairs.append((len_input, count_input))
        page.update()

    def on_add_pair(e):
        add_input_pair()


    def on_culc(e):
        required_pieces = []
        for len_input, count_input in input_pairs:
            try:
                length = int(len_input.value)
                count = int(count_input.value)
                required_pieces.append((length, count))
            except:
                print("Некорректный ввод, пропущено.")

        try:
            material_len = int(material_form_input.value)
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Введите корректную длину материала!"))
            page.snack_bar.open = True
            page.update()
            return

        plan = greedy_bin_packing(material_len, required_pieces)
        total_leftover = sum(b["remaining"] for b in plan)

        rows = []
        for i, bin in enumerate(plan, 1):
            cuts_str = ", ".join(str(cut) for cut in bin["cuts"])
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(f"Заготовка {i}")),
                        ft.DataCell(ft.Text(cuts_str)),
                        ft.DataCell(ft.Text(f"{bin['remaining']} мм")),
                    ]
                )
            )

        table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Заготовка")),
                ft.DataColumn(ft.Text("Резки")),
                ft.DataColumn(ft.Text("Остаток (мм)")),
            ],
            rows=rows,
            column_spacing=40,
            heading_row_color=ft.Colors.BLUE_GREY_50,
        )

        page.table_container.content.controls.clear()
        page.table_container.content.controls.append(table)

        print(f"\nВсего заготовок: {len(plan)}")
        print(f"Суммарный остаток: {total_leftover} мм")

        console_info = write_information(plan)
        print(console_info)


        page.snack_bar = ft.SnackBar(
        content=ft.Text(console_info),
        bgcolor=ft.Colors.GREEN_400 if "успешно" in console_info else ft.Colors.RED_400,
        duration=3000  # 3 секунды
        )
        page.snack_bar.open = True
        page.update()

    def on_clear(e):
        input_pairs.clear()
        input_fields_column.controls.clear()
        material_form_input.value =  ""
        add_input_pair()
        page.table_container.content.controls.clear()
        page.update()


    add_button = ft.ElevatedButton("Добавить пару", on_click=on_add_pair)
    final_button = ft.ElevatedButton("Рассчитать", on_click=on_culc)
    clear_button = ft.ElevatedButton("Очистить", on_click=on_clear)

    left_column = ft.Column(
        controls=[
            ft.ResponsiveRow(
                controls=[
                    ft.Text("Размер раскройного материала:", col={"md": 8}, size=20),
                    material_form_input,
                ],
            ),
            ft.Text("Пары размер-количество:", size=20),
            input_fields_column,
            ft.Row([add_button, final_button, clear_button], spacing=20, alignment=ft.MainAxisAlignment.START),
            page.table_container,
        ],
        spacing=20,
        width=600,
        alignment=ft.MainAxisAlignment.START,
    )

    page.add(
        ft.Row(
            controls=[left_column],
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.START,
        )
    )

    add_input_pair()

ft.app(main)
