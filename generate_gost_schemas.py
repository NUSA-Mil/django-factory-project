import os
import sys
import django

# Настройка окружения Django для доступа к моделям
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

import pydot
from django.apps import apps

# Константы для оформления по ГОСТ (строгие шрифты и цвета)
FONT_NAME = "Arial"
BG_MAIN_NODE = "#F5F5F5"      # Светло-серый фон сущностей
BG_HEADER_NODE = "#E0E0E0"    # Выделенный заголовок таблицы
BORDER_COLOR = "#000000"      # Строгие черные границы

def create_logical_schema():
    """Генерация логической схемы данных по ГОСТ 20886-85 с принудительным UTF-8"""
    # КРИТИЧЕСКОЕ ИСПРАВЛЕНИЕ: принудительно задаем charset и кодировку для pydot
    graph = pydot.Dot(graph_type="digraph", rankdir="LR", splines="true", overlap="false", charset="utf-8")
    graph.set_node_defaults(fontname=FONT_NAME, fontsize="10", shape="record", style="filled", fillcolor=BG_MAIN_NODE, color=BORDER_COLOR)
    graph.set_edge_defaults(fontname=FONT_NAME, fontsize="9", color="#333333", arrowhead="vee")

    entities = {
        "User": r"Пользователь (Django)|{Имя пользователя\lEmail\lДата регистрации\l}",
        "Group": r"Группа прав (Django)|{Название группы\l}",
        "Role": r"Роль|{Название роли\l}",
        "UserProfile": r"Профиль пользователя|{Телефон\lБиография\lАватар профиля\l}",
        "Category": r"Категория товаров|{Название категории\lОписание\lИзображение\l}",
        "Manufacturer": r"Производитель|{Название компании\lСтрана\lОписание\l}",
        "Product": r"Товар (Стройматериал)|{Наименование\lЦена за единицу\lЕдиница измерения\lОписание\lИзображение\lДоступность\l}",
        "Warehouse": r"Склад|{Название склада\lАдрес\lТелефон\l}",
        "Stock": r"Запас на складе|{Количество товара\l}",
        "Review": r"Отзыв|{Оценка (1-5)\lТекст отзыва\lДата публикации\l}",
        "Cart": r"Корзина|{Дата создания\l}",
        "CartItem": r"Товар в корзине|{Количество\l}"
    }

    for node_id, label in entities.items():
        graph.add_node(pydot.Node(node_id, label=f"{{ {label} }}"))

    relations = [
        ("User", "UserProfile", "расширяется"),
        ("Group", "Role", "соответствует"),
        ("UserProfile", "Role", "наделен"),
        ("Product", "Category", "относится к"),
        ("Product", "Manufacturer", "произведен"),
        ("Stock", "Product", "содержит товар"),
        ("Stock", "Warehouse", "размещен на"),
        ("Review", "Product", "оставлен к"),
        ("Review", "UserProfile", "авторство"),
        ("Cart", "UserProfile", "принадлежит"),
        ("CartItem", "Cart", "внутри"),
        ("CartItem", "Product", "ссылается на")
    ]

    for src, dst, label in relations:
        graph.add_edge(pydot.Edge(src, dst, label=f" {label} "))

    output_path = "gost_logical_schema.png"
    # Пишем бинарный поток с явным указанием кодировки UTF-8 в компилятор dot
    graph.write_png(output_path, encoding="utf-8")
    print(f"[УСПЕХ] Логическая схема очищена и сохранена в: {output_path}")

def create_physical_schema():
    """Генерация физической схемы данных (структура таблиц PostgreSQL) с принудительным UTF-8"""
    graph = pydot.Dot(graph_type="digraph", rankdir="TB", splines="polyline", charset="utf-8")
    graph.set_node_defaults(fontname=FONT_NAME, fontsize="10", shape="none")
    graph.set_edge_defaults(fontname=FONT_NAME, fontsize="9", color="#000000", arrowhead="crow", arrowtail="none", dir="both")

    app_models = apps.get_app_config('materials').get_models()
    
    for model in app_models:
        table_name = model._meta.db_table
        model_name = model.__name__
        
        html_label = f'<table border="0" cellborder="1" cellspacing="0" cellpadding="4" bgcolor="{BG_MAIN_NODE}">'
        html_label += f'<tr><td bgcolor="{BG_HEADER_NODE}" align="center" colspan="3"><b>{table_name} ({model_name})</b></td></tr>'
        
        for field in model._meta.get_fields():
            if not field.concrete or field.many_to_many or field.one_to_many:
                continue
                
            field_name = field.name
            field_type = field.get_internal_type()
            
            key_type = ""
            if hasattr(field, 'primary_key') and field.primary_key:
                key_type = "<b>PK</b>"
                field_name = f"<u>{field_name}</u>"
            elif field.is_relation:
                key_type = "FK"
                field_name = f"{field_name}_id"
                
            html_label += f'<tr><td align="left">{field_name}</td><td align="left" color="#555555">{field_type}</td><td align="center">{key_type}</td></tr>'
            
        html_label += '</table>'
        graph.add_node(pydot.Node(table_name, label=f'<{html_label}>'))

    for model in app_models:
        src_table = model._meta.db_table
        for field in model._meta.get_fields():
            if field.is_relation and field.concrete and not field.many_to_many and not field.one_to_many:
                try:
                    dst_table = field.related_model._meta.db_table
                    if dst_table.startswith('materials_'):
                        graph.add_edge(pydot.Edge(src_table, dst_table, label="1..*"))
                except AttributeError:
                    pass

    output_path = "gost_physical_schema.png"
    # Сохраняем физическую схему тоже строго в UTF-8
    graph.write_png(output_path, encoding="utf-8")
    print(f"[УСПЕХ] Физическая схема очищена и сохранена в: {output_path}")

if __name__ == "__main__":
    print("Запуск исцеления кодировки схем согласно ГОСТ 20886-85...")
    create_logical_schema()
    create_physical_schema()
    print("Все схемы успешно перегенерированы в нормальном виде!")