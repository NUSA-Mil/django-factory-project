import os

def build_clean_logical_drawio():
    # --- НАСТРОЙКИ КООРДИНАТ ДЛЯ КРАСИВОГО РАСПОЛОЖЕНИЯ ТАБЛИЦ ---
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

    # --- ЧИСТЫЕ ЛОГИЧЕСКИЕ ДАННЫЕ (Только бизнес-названия полей) ---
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
        "materials_cart": ("Корзины", ["Владелец корзины", "Дата создания"]),
        "materials_cartitem": ("Товары в корзине", ["Корзина", "Товар", "Количество товара"])
    }

    # --- ТОЧНЫЕ ЛОГИЧЕСКИЕ СВЯЗИ МЕЖДУ СТРОКАМИ СУЩНОСТЕЙ ---
    # Формат: (Сущность-источник, Индекс строки-атрибута, Сущность-цель, Индекс строки-атрибута, Тип связи)
    log_relations = [
        ("materials_role", 1, "auth_group", 0, "1-1"),             # Группа прав системы -> Название группы
        ("materials_userprofile", 4, "auth_user", 0, "1-1"),        # Данные пользователя -> Имя пользователя
        ("materials_userprofile", 3, "materials_role", 0, "1-M"),    # Роль пользователя -> Название роли
        ("materials_product", 1, "materials_category", 0, "1-M"),    # Категория товара -> Название категории
        ("materials_product", 2, "materials_manufacturer", 0, "1-M"),# Производитель товара -> Название компании
        ("materials_stock", 1, "materials_product", 0, "1-M"),      # Товар -> Наименование товара
        ("materials_stock", 2, "materials_warehouse", 0, "1-M"),    # Склад -> Название склада
        ("materials_review", 0, "materials_product", 0, "1-M"),     # Товар -> Наименование товара
        ("materials_review", 1, "materials_userprofile", 0, "1-M"), # Автор отзыва -> Номер телефона (профиль)
        ("materials_cart", 0, "materials_userprofile", 0, "1-1"),   # Владелец корзины -> Номер телефона (профиль)
        ("materials_cartitem", 0, "materials_cart", 0, "1-M"),      # Корзина -> Владелец корзины
        ("materials_cartitem", 1, "materials_product", 0, "1-M"),   # Товар -> Наименование товара
    ]

    elements = []

    # Генерируем XML-представление для таблиц (сущностей)
    for t_key, (t_title, t_fields) in log_data.items():
        x, y = positions[t_key]
        table_id = f"log_{t_key}"
        # Стиль для чистой одноколоночной таблицы draw.io без внутренних вертикальных разделителей
        table_style = "shape=table;startSize=30;container=1;collapsible=1;childLayout=tableRows;rowLines=1;columnLines=0;fontFamily=Arial;fontSize=12;fontStyle=1;align=center;fillColor=#F5F5F5;strokeColor=#000000;html=1;"
        t_height = 30 + (len(t_fields) * 26)
        
        elements.append(
            f'        <mxCell id="{table_id}" value="{t_title}" style="{table_style}" vertex="1" parent="1">\n'
            f'          <mxGeometry x="{x}" y="{y}" width="220" height="{t_height}" as="geometry" />\n'
            f'        </mxCell>'
        )

        for r_idx, f_name in enumerate(t_fields):
            row_id = f"{table_id}_row_{r_idx}"
            # Активируем точки соединения по бокам строки (points=[[0,0.5],[1,0.5]])
            row_style = "shape=tableRow;horizontal=1;startSize=0;swimlaneHead=0;swimlaneBody=0;top=0;left=0;bottom=0;right=0;collapsible=0;dropTarget=0;fillColor=none;points=[[0,0.5],[1,0.5]];html=1;"
            elements.append(
                f'        <mxCell id="{row_id}" value="" style="{row_style}" vertex="1" parent="{table_id}">\n'
                f'          <mxGeometry y="{30 + r_idx * 26}" width="220" height="26" as="geometry" />\n'
                f'        </mxCell>'
            )

            # Ячейка данных внутри строки — растянута на всю ширину, чистый текст с отступом слева
            cell_style = "shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;align=left;verticalAlign=middle;spacingLeft=10;fontFamily=Arial;fontSize=11;fontStyle=0;html=1;"
            elements.append(
                f'        <mxCell id="{row_id}_txt" value="{f_name}" style="{cell_style}" vertex="1" parent="{row_id}">\n'
                f'          <mxGeometry width="220" height="26" as="geometry" />\n'
                f'        </mxCell>'
            )

    # Генерируем точечные связи ("вороньи лапки") между строками атрибутов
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

    log_content = "\n".join(elements)

    # Сборка финальной структуры draw.io xml файла
    final_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="Electron" agent="DjangoFactoryScript" type="device">
  <diagram id="CleanLogicalSchemaPage" name="Логическая схема (Бизнес-поля)">
    <mxGraphModel dx="1200" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
{log_content}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

    output_filename = "logical_factory_schema.drawio"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(final_xml)
        
    print(f"\n[УСПЕХ] Чистая логическая схема успешно сформирована!")
    print(f"Файл сохранен: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    build_clean_logical_drawio()