🤓 Установка зависимостей -> poetry install

✅ pytest -v --alluredir=allure-results
✅ allure serve allure-results

![alt text](image.png)

<pre>
├─ conftest.py                  # фикстуры pytest, опции CLI, скриншоты/HTML при падениях
├─ pages/
│  ├─ base_page.py              # базовые ожидания и действия
│  ├─ login_page.py             # логин (Demo Web Shop)
│  ├─ register_page.py          # регистрация (Demo Web Shop)
│  └─ search_page.py            # поиск (Demo Web Shop)
└─ tests/
   ├─ test_auth.py              # логин: успех/ошибка (Demo Web Shop)
   ├─ test_registration.py      # регистрация: успех/дубликат (Demo Web Shop)
   ├─ test_search.py            # поиск: результаты/нет результатов (Demo Web Shop)
   └─ test_saucedemo_auth.py    # логин на SauceDemo: успех/ошибка
</pre>