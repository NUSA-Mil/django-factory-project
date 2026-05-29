-- 1. Наполнение встроенных групп Django (для связи OneToOne с Role)
INSERT INTO auth_group (id, name) VALUES
(1, 'Admins'),
(2, 'Managers'),
(3, 'Clients')
ON CONFLICT (id) DO NOTHING;

-- 2. Наполнение таблицы Ролей (Role)
INSERT INTO materials_role (id, name, django_group_id) VALUES
(1, 'Администратор', 1),
(2, 'Менеджер', 2),
(3, 'Клиент', 3)
ON CONFLICT (id) DO NOTHING;

-- 3. Наполнение стандартных пользователей Django (auth_user)
-- Добавлены пустые значения для first_name и last_name, чтобы пройти проверку NOT NULL
INSERT INTO auth_user (id, username, first_name, last_name, password, email, is_superuser, is_staff, is_active, date_joined) VALUES
(1, 'иван_директор', '', '', 'pbkdf2_sha256$600000$xyz$eG9PZnpIdmNmMTIzNDU2Nzg5MGFiY2RlZmdoaWprbG0=', 'ivan@factory.ru', 1, 1, 1, CURRENT_TIMESTAMP),
(2, 'анна_продажи', '', '', 'pbkdf2_sha256$600000$xyz$eG9PZnpIdmNmMTIzNDU2Nzg5MGFiY2RlZmdoaWprbG0=', 'anna@factory.ru', 0, 1, 1, CURRENT_TIMESTAMP),
(3, 'петр_покупатель', '', '', 'pbkdf2_sha256$600000$xyz$eG9PZnpIdmNmMTIzNDU2Nzg5MGFiY2RlZmdoaWprbG0=', 'petr@mail.ru', 0, 0, 1, CURRENT_TIMESTAMP)
ON CONFLICT (id) DO NOTHING;

-- 4. Наполнение профилей пользователей (UserProfile)
INSERT INTO materials_userprofile (id, phone, bio, avatar, role_id, user_id) VALUES
(1, '+7 (999) 111-22-33', 'Директор завода', NULL, 1, 1),
(2, '+7 (999) 444-55-66', 'Отдел продаж стройматериалов', NULL, 2, 2),
(3, '+7 (999) 777-88-99', 'Постоянный оптовый покупатель', NULL, 3, 3)
ON CONFLICT (id) DO NOTHING;

-- 5. Наполнение таблицы Категорий (Category)
INSERT INTO materials_category (id, name, description, image) VALUES
(1, 'Стеновые материалы', 'Кирпич, газобетонные блоки и пазогребневые плиты для возведения стен.', 'categories/bricks.jpg'),
(2, 'Сухие смеси', 'Цемент, штукатурка, шпаклевка и клеевые составы высокого качества.', 'categories/mixes.jpg'),
(3, 'Теплоизоляция', 'Минеральная вата, пенополистирол и экструдированный пенопласт.', 'categories/insulation.jpg')
ON CONFLICT (id) DO NOTHING;

-- 6. Наполнение таблицы Производителей (Manufacturer)
INSERT INTO materials_manufacturer (id, name, country, description) VALUES
(1, 'ООО Магма-Строй', 'Россия', 'Ведущий завод по производству сухих строических смесей и гипса.'),
(2, 'ЕвроБлок Корп', 'Беларусь', 'Современное предприятие по выпуску высокоточного автоклавного газобетона.'),
(3, 'ТехноИзол', 'Россия', 'Специализируется на производстве негорючей каменной ваты.')
ON CONFLICT (id) DO NOTHING;

-- 7. Наполнение таблицы Товаров (Product)
INSERT INTO materials_product (id, name, price, unit, description, image, is_available, category_id, manufacturer_id) VALUES
(1, 'Газобетонный блок D500 (600х300х200)', 150.00, 'шт.', 'Стеновой блок автоклавного твердения. Идеальная геометрия, высокая теплоизоляция.', 'products/block_d500.jpg', 1, 1, 2),
(2, 'Кирпич облицовочный красный М150', 25.50, 'шт.', 'Керамический пустотелый кирпич для облицовки фасадов зданий.', 'products/brick_red.jpg', 1, 1, 1),
(3, 'Цемент М400 ЦЕМ II (50 кг)', 450.00, 'мешок', 'Портландцемент для приготовления строительных растворов и бетона.', 'products/cement_m400.jpg', 1, 2, 1),
(4, 'Штукатурка гипсовая (30 кг)', 380.00, 'мешок', 'Выравнивающая штукатурка для внутренних работ в сухих помещениях.', 'products/plaster.jpg', 1, 2, 1),
(5, 'Минеральная вата Техноакустик (50 мм)', 1200.00, 'уп.', 'Негорючие плиты из каменной ваты для надежной звуко- и теплоизоляции стен.', 'products/minvata.jpg', 1, 3, 3)
ON CONFLICT (id) DO NOTHING;

-- 8. Наполнение таблицы Складов (Warehouse)
INSERT INTO materials_warehouse (id, name, address, phone) VALUES
(1, 'Центральный склад (Север)', 'г. Москва, ул. Заводская, д. 12', '+7 (495) 111-22-33'),
(2, 'Склад Логистики (Юг)', 'г. Подольск, ул. Промышленная, д. 5', '+7 (495) 444-55-66')
ON CONFLICT (id) DO NOTHING;

-- 9. Наполнение таблицы Наличия на складах (Stock)
INSERT INTO materials_stock (id, quantity, product_id, warehouse_id) VALUES
(1, 5000, 1, 1),
(2, 2500, 1, 2),
(3, 15000, 2, 1),
(4, 800, 3, 1),
(5, 1200, 3, 2),
(6, 450, 5, 2)
ON CONFLICT (id) DO NOTHING;

-- 10. Наполнение таблицы Отзывов (Review)
INSERT INTO materials_review (id, rating, text, created_at, product_id, user_id) VALUES
(1, 5, 'Отличные блоки, сколов практически нет. Геометрия идеальная, дом возвели быстро.', CURRENT_TIMESTAMP, 1, 3),
(2, 4, 'Цемент хороший, схватывается как положено. Но мешки пылят при разгрузке.', CURRENT_TIMESTAMP, 3, 3)
ON CONFLICT (id) DO NOTHING;