import os

def build_perfect_drawio_xml():
    # --- НАСТРОЙКИ КООРДИНАТ ДЛЯ КРАСИВОГО РАСПОЛОЖЕНИЯ НА СЕТКЕ ---
    positions = {
        "auth_group": (60, 60),
        "materials_role": (400, 60),
        "auth_user": (60, 240),
        "materials_userprofile": (400, 240),
        "materials_cart": (400, 560),
        "materials_cartitem": (760, 560),
        "materials_review": (760, 240),
        "materials_product": (1120, 240),
        "materials_category": (1480, 120),
        "materials_manufacturer": (1480, 380),
        "materials_stock": (1120, 640),
        "materials_warehouse": (1480, 640),
    }

    # --- ДАННЫЕ ФИЗИЧЕСКОЙ СХЕМЫ (3 колонки: Имя, Тип, Ключ) ---
    phys_data = {
        "auth_group": ("auth_group", [("id", "int", "PK"), ("name", "varchar(150)", "")]),
        "auth_user": ("auth_user", [("id", "int", "PK"), ("username", "varchar(150)", ""), ("password", "varchar(128)", ""), ("email", "varchar(254)", ""), ("is_superuser", "boolean", ""), ("is_staff", "boolean", ""), ("is_active", "boolean", ""), ("date_joined", "timestamp", "")]),
        "materials_role": ("materials_role", [("id", "int", "PK"), ("name", "varchar(50)", ""), ("django_group_id", "int", "FK")]),
        "materials_userprofile": ("materials_userprofile", [("id", "int", "PK"), ("phone", "varchar(20)", ""), ("bio", "text", ""), ("avatar", "varchar(100)", ""), ("role_id", "int", "FK"), ("user_id", "int", "FK")]),
        "materials_category": ("materials_category", [("id", "int", "PK"), ("name", "varchar(100)", ""), ("description", "text", ""), ("image", "varchar(100)", "")]),
        "materials_manufacturer": ("materials_manufacturer", [("id", "int", "PK"), ("name", "varchar(150)", ""), ("country", "varchar(100)", ""), ("description", "text", "")]),
        "materials_product": ("materials_product", [("id", "int", "PK"), ("name", "varchar(200)", ""), ("price", "numeric(10,2)", ""), ("unit", "varchar(20)", ""), ("description", "text", ""), ("image", "varchar(100)", ""), ("is_available", "boolean", ""), ("category_id", "int", "FK"), ("manufacturer_id", "int", "FK")]),
        "materials_warehouse": ("materials_warehouse", [("id", "int", "PK"), ("name", "varchar(100)", ""), ("address", "varchar(255)", ""), ("phone", "varchar(20)", "")]),
        "materials_stock": ("materials_stock", [("id", "int", "PK"), ("quantity", "int", ""), ("product_id", "int", "FK"), ("warehouse_id", "int", "FK")]),
        "materials_review": ("materials_review", [("id", "int", "PK"), ("rating", "int", ""), ("text", "text", ""), ("created_at", "timestamp", ""), ("product_id", "int", "FK"), ("user_id", "int", "FK")]),
        "materials_cart": ("materials_cart", [("id", "int", "PK"), ("created_at", "timestamp", ""), ("user_id", "int", "FK")]),
        "materials_cartitem": ("materials_cartitem", [("id", "int", "PK"), ("quantity", "int", ""), ("cart_id", "int", "FK"), ("product_id", "int", "FK")])
    }

    # --- ДАННЫЕ ЛОГИЧЕСКОЙ СХЕМЫ (Только русские бизнес-названия полей) ---
    log_data = {
        "auth_group": ("Группы пользователей", ["Название группы"]),
        "auth_user": ("Базовые пользователи", ["Имя пользователя", "Пароль", "Электронная почта", "Статус суперпользователя", "Статус персонала", "Статус активен", "Дата регистрации"]),
        "materials_role": ("Роли", ["Название роли", "Группа прав системы"]),
        "materials_userprofile": ("Профили пользователей", ["Номер телефона", "Биография", "Аватар профиля", "Роль пользователя", "Данные пользователя"]),
        "materials_category": ("Категории товаров", ["Название категории", "Описание категории", "Изображение категории"]),
        "materials_manufacturer": ("Производители", ["Название компании", "Страна производства", "Описание производителя"]),
        "materials_product": ("Товары / Стройматериалы", ["Наименование товара", "Категория товара", "Производитель товара", "Цена за единицу", "Единица измерения", "Подробное описание", "Изображение товара", "Статус в наличии"]),
        "materials_warehouse": ("Склады", ["Название склада", "Адрес склада", "Телефон склада"]),
        "materials_stock": ("Запасы на складах", ["Количество товара", "Товар", "Склад"]),
        "materials_review": ("Отзывы к товарам", ["Товар", "Автор отзыва", "Оценка товара", "Текст отзыва", "Дата публикации"]),
        "materials_cart": ("Корзины", ["Владелец tobacco / корзины", "Дата создания"]),
        "materials_cartitem": ("Товары в корзине", ["Корзина", "Товар", "Количество товара"])
    }

    # --- КАРТА ТОЧНЫХ ТОЧЕК СВЯЗИ (Какая строка FK ведет к какой строке PK) ---
    # Формат: (Таблица-источник, Индекс строки FK, Таблица-цель, Индекс строки PK, Тип связи)
    detailed_relations = [
        ("materials_role", 2, "auth_group", 0, "1-1"),            # django_group_id -> id
        ("materials_userprofile", 5, "auth_user", 0, "1-1"),       # user_id -> id
        ("materials_userprofile", 4, "materials_role", 0, "1-M"),   # role_id -> id
        ("materials_product", 7, "materials_category", 0, "1-M"),   # category_id -> id
        ("materials_product", 8, "materials_manufacturer", 0, "1-M"), # manufacturer_id -> id
        ("materials_stock", 2, "materials_product", 0, "1-M"),     # product_id -> id
        ("materials_stock", 3, "materials_warehouse", 0, "1-M"),   # warehouse_id -> id
        ("materials_review", 4, "materials_product", 0, "1-M"),    # product_id -> id
        ("materials_review", 5, "materials_userprofile", 0, "1-M"), # user_id -> id
        ("materials_cart", 2, "materials_userprofile", 0, "1-1"),  # user_id -> id
        ("materials_cartitem", 2, "materials_cart", 0, "1-M"),     # cart_id -> id
        ("materials_cartitem", 3, "materials_product", 0, "1-M"),  # product_id -> id
    ]

    def build_phys_page():
        elements = []
        # Отрисовка физических 3-колоночных таблиц
        for t_key, (t_title, t_fields) in phys_data.items():
            x, y = positions[t_key]
            table_id = f"phys_{t_key}"
            table_style = "shape=table;startSize=30;container=1;collapsible=1;childLayout=tableRows;rowLines=1;columnLines=1;fontFamily=Arial;fontSize=12;fontStyle=1;align=center;fillColor=#EAEAEA;strokeColor=#000000;html=1;"
            t_height = 30 + (len(t_fields) * 26)
            
            elements.append(
                f'        <mxCell id="{table_id}" value="{t_title}" style="{table_style}" vertex="1" parent="1">\n'
                f'          <mxGeometry x="{x}" y="{y}" width="260" height="{t_height}" as="geometry" />\n'
                f'        </mxCell>'
            )

            for r_idx, (f_name, f_type, f_key) in enumerate(t_fields):
                row_id = f"{table_id}_row_{r_idx}"
                row_style = "shape=tableRow;horizontal=1;startSize=0;swimlaneHead=0;swimlaneBody=0;top=0;left=0;bottom=0;right=0;collapsible=0;dropTarget=0;fillColor=none;points=[[0,0.5],[1,0.5]];html=1;"
                elements.append(
                    f'        <mxCell id="{row_id}" value="" style="{row_style}" vertex="1" parent="{table_id}">\n'
                    f'          <mxGeometry y="{30 + r_idx * 26}" width="260" height="26" as="geometry" />\n'
                    f'        </mxCell>'
                )

                # C1: Ключ (PK/FK)
                cell_k_style = "shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontFamily=Arial;fontSize=10;fontStyle=1;align=center;verticalAlign=middle;html=1;"
                elements.append(
                    f'        <mxCell id="{row_id}_c1" value="{f_key}" style="{cell_k_style}" vertex="1" parent="{row_id}">\n'
                    f'          <mxGeometry width="35" height="26" as="geometry" />\n'
                    f'        </mxCell>'
                )

                # C2: Имя поля (с подчеркиванием, если PK)
                f_style = "4" if f_key == "PK" else "0"
                cell_n_style = f"shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;align=left;verticalAlign=middle;spacingLeft=6;fontFamily=Arial;fontSize=11;fontStyle={f_style};html=1;"
                elements.append(
                    f'        <mxCell id="{row_id}_c2" value="{f_name}" style="{cell_n_style}" vertex="1" parent="{row_id}">\n'
                    f'          <mxGeometry x="35" width="135" height="26" as="geometry" />\n'
                    f'        </mxCell>'
                )

                # C3: Тип данных БД
                cell_t_style = "shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;align=left;verticalAlign=middle;spacingLeft=6;fontFamily=Arial;fontSize=10;fontColor=#555555;html=1;"
                elements.append(
                    f'        <mxCell id="{row_id}_c3" value="{f_type}" style="{cell_t_style}" vertex="1" parent="{row_id}">\n'
                    f'          <mxGeometry x="170" width="90" height="26" as="geometry" />\n'
                    f'        </mxCell>'
                )

        # Рендеринг точных связей между строками PK и FK
        for edge_idx, (src_t, src_r, dst_t, dst_r, r_type) in enumerate(detailed_relations):
            edge_id = f"phys_edge_{edge_idx}"
            src_node = f"phys_{src_t}_row_{src_r}"
            dst_node = f"phys_{dst_t}_row_{dst_r}"
            
            if r_type == "1-1":
                edge_style = "edgeStyle=orthogonalEdgeStyle;fontSize=10;html=1;endArrow=ERone;startArrow=ERone;endSize=8;startSize=8;rounded=1;strokeColor=#000000;strokeWidth=1.2;"
            else:
                edge_style = "edgeStyle=orthogonalEdgeStyle;fontSize=10;html=1;endArrow=ERone;startArrow=ERmany;endSize=8;startSize=8;rounded=1;strokeColor=#000000;strokeWidth=1.2;"

            elements.append(
                f'        <mxCell id="{edge_id}" style="{edge_style}" edge="1" parent="1" source="{src_node}" target="{dst_node}">\n'
                f'          <mxGeometry relative="1" as="geometry" />\n'
                f'        </mxCell>'
            )
        return "\n".join(elements)

    def build_log_page():
        elements = []
        # Отрисовка логических ЧИСТЫХ одноколоночных таблиц без типов
        for t_key, (t_title, t_fields) in log_data.items():
            x, y = positions[t_key]
            table_id = f"log_{t_key}"
            table_style = "shape=table;startSize=30;container=1;collapsible=1;childLayout=tableRows;rowLines=1;columnLines=0;fontFamily=Arial;fontSize=12;fontStyle=1;align=center;fillColor=#F5F5F5;strokeColor=#000000;html=1;"
            t_height = 30 + (len(t_fields) * 26)
            
            elements.append(
                f'        <mxCell id="{table_id}" value="{t_title}" style="{table_style}" vertex="1" parent="1">\n'
                f'          <mxGeometry x="{x}" y="{y}" width="220" height="{t_height}" as="geometry" />\n'
                f'        </mxCell>'
            )

            for r_idx, f_name in enumerate(t_fields):
                row_id = f"{table_id}_row_{r_idx}"
                row_style = "shape=tableRow;horizontal=1;startSize=0;swimlaneHead=0;swimlaneBody=0;top=0;left=0;bottom=0;right=0;collapsible=0;dropTarget=0;fillColor=none;points=[[0,0.5],[1,0.5]];html=1;"
                elements.append(
                    f'        <mxCell id="{row_id}" value="" style="{row_style}" vertex="1" parent="{table_id}">\n'
                    f'          <mxGeometry y="{30 + r_idx * 26}" width="220" height="26" as="geometry" />\n'
                    f'        </mxCell>'
                )

                # Единая широкая текстовая ячейка (без правых колонок типов)
                cell_style = "shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;align=left;verticalAlign=middle;spacingLeft=10;fontFamily=Arial;fontSize=11;fontStyle=0;html=1;"
                elements.append(
                    f'        <mxCell id="{row_id}_txt" value="{f_name}" style="{cell_style}" vertex="1" parent="{row_id}">\n'
                    f'          <mxGeometry width="220" height="26" as="geometry" />\n'
                    f'        </mxCell>'
                )

        # Связи для логической страницы (по логическим индексам строк)
        # Так как в логической схеме нет строк id на первой позиции у зависимых таблиц, 
        # индексы FK смещаются на 1 позицию вверх.
        log_relations = [
            ("materials_role", 1, "auth_group", 0, "1-1"),
            ("materials_userprofile", 4, "auth_user", 0, "1-1"),
            ("materials_userprofile", 3, "materials_role", 0, "1-M"),
            ("materials_product", 1, "materials_category", 0, "1-M"),
            ("materials_product", 2, "materials_manufacturer", 0, "1-M"),
            ("materials_stock", 1, "materials_product", 0, "1-M"),
            ("materials_stock", 2, "materials_warehouse", 0, "1-M"),
            ("materials_review", 0, "materials_product", 0, "1-M"),
            ("materials_review", 1, "materials_userprofile", 0, "1-M"),
            ("materials_cart", 0, "materials_userprofile", 0, "1-1"),
            ("materials_cartitem", 0, "materials_cart", 0, "1-M"),
            ("materials_cartitem", 1, "materials_product", 0, "1-M"),
        ]

        for edge_idx, (src_t, src_r, dst_t, dst_r, r_type) in enumerate(log_relations):
            edge_id = f"log_edge_{edge_idx}"
            src_node = f"log_{src_t}_row_{src_r}"
            dst_node = f"log_{dst_t}_row_{dst_r}"
            
            if r_type == "1-1":
                edge_style = "edgeStyle=orthogonalEdgeStyle;fontSize=10;html=1;endArrow=ERone;startArrow=ERone;endSize=8;startSize=8;rounded=1;strokeColor=#000000;strokeWidth=1.2;"
            else:
                edge_style = "edgeStyle=orthogonalEdgeStyle;fontSize=10;html=1;endArrow=ERone;startArrow=ERmany;endSize=8;startSize=8;rounded=1;strokeColor=#000000;strokeWidth=1.2;"

            elements.append(
                f'        <mxCell id="{edge_id}" style="{edge_style}" edge="1" parent="1" source="{src_node}" target="{dst_node}">\n'
                f'          <mxGeometry relative="1" as="geometry" />\n'
                f'        </mxCell>'
            )
        return "\n".join(elements)

    # Компонуем обе вкладки в один файл
    phys_content = build_phys_page()
    log_content = build_log_page()

    final_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="Electron" agent="DjangoFactoryScript" type="device">
  <diagram id="PhysPageID" name="1. Физическая схема (БД)">
    <mxGraphModel dx="1200" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
{phys_content}
      </root>
    </mxGraphModel>
  </diagram>
  <diagram id="LogPageID" name="2. Логическая схема (Только бизнес-поля)">
    <mxGraphModel dx="1200" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
{log_content}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

    output_filename = "perfect_factory_diagrams.drawio"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(final_xml)
        
    print(f"\n[УСПЕХ] Обе схемы с точечной привязкой PK-FK успешно сгенерированы!")
    print(f"Файл сохранен: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    build_perfect_drawio_xml()