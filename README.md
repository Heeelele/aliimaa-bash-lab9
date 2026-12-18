

\# Lab09 — Error Handling



\## 1. Лабораторийн ажлын зорилго



Flask ашиглан веб системийн алдаа боловсруулах

механизм хэрэгжүүлэх, өгөгдлийн сантай ажиллах,

API хүсэлтийг шалгах, алдааг лог файлд бүртгэх.



\## 2. Ашигласан технологи



\- Python 3.12.10

\- Flask 2.3.3

\- Flask-SQLAlchemy 3.0.5

\- SQLAlchemy 2.0.21

\- SQLite

\- Pytest 7.4.2

\- Pytest-cov 4.1.0

\- HTML, CSS

\- Windows CMD



\## 3. Төслийн бүтэц



Lab09/

├── app/

│   ├── \_\_init\_\_.py

│   └── error\_handlers.py

├── exceptions/

│   └── base.py

├── services/

│   └── product\_service.py

├── routes/

│   └── products.py

├── utils/

│   ├── error\_handler.py

│   └── logger.py

├── templates/

│   └── errors/

│       ├── 400.html

│       ├── 404.html

│       └── 500.html

├── tests/

│   ├── test\_products.py

│   └── test\_additional.py

├── results/

│   ├── pytest-results.txt

│   ├── coverage-results.txt

│   └── environment.txt

├── logs/

├── database.py

├── models.py

├── app.py

├── requirements.txt

├── requirements-dev.txt

└── README.md



\## 4. Алдаа боловсруулах классууд



| Exception | HTTP Status | Тайлбар |

|---|---:|---|

| AppError | 500 | Үндсэн алдааны класс |

| ValidationError | 400 | Буруу өгөгдөл |

| NotFoundError | 404 | Өгөгдөл олдоогүй |

| DatabaseError | 500 | Өгөгдлийн сангийн алдаа |



\## 5. API Endpoint



| Method | Endpoint | Үйлдэл |

|---|---|---|

| POST | /api/products | Бүтээгдэхүүн бүртгэх |

| GET | /api/products/{id} | Бүтээгдэхүүн авах |

| PUT | /api/products/{id} | Бүтээгдэхүүн шинэчлэх |



\## 6. Системийн ажиллагаа



Хэрэглэгчээс ирсэн API хүсэлтийг routes хэсэг

хүлээн авч ProductService рүү дамжуулна.



ProductService нь өгөгдлийг шалгаж,

SQLite өгөгдлийн сантай ажиллана.



Алдаа гарсан үед custom exception үүсгэж,

error handler ашиглан тохирох HTTP status

болон алдааны мэдээллийг буцаана.



Өгөгдлийн сангийн алдаа гарвал rollback хийж,

алдааг лог файлд бүртгэнэ.



\## 7. Автомат тестийн үр дүн



| Үзүүлэлт | Үр дүн |

|---|---:|

| Нийт тест | 33 |

| Амжилттай тест | 33 |

| Амжилтгүй тест | 0 |

| Тестийн амжилт | 100% |

| Code Coverage | 97% |



Анхны 12 тестийн хамралт 75% байсан.

Нэмэлт 21 тест бичсэнээр нийт хамралт

97% болж сайжирсан.



\## 8. Coverage үр дүн



| Файл | Coverage |

|---|---:|

| database.py | 100% |

| models.py | 100% |

| exceptions/base.py | 100% |

| routes/products.py | 100% |

| utils/error\_handler.py | 100% |

| services/product\_service.py | 99% |

| app/\_\_init\_\_.py | 96% |

| app/error\_handlers.py | 94% |

| utils/logger.py | 91% |

| Нийт | 97% |



\## 9. Систем ажиллуулах



```cmd

py -3.12 -m venv .venv

.venv\\Scripts\\activate.bat

python -m pip install -r requirements.txt

python -m pip install -r requirements-dev.txt

python app.py

```



Browser:



http://127.0.0.1:5000



\## 10. Тест ажиллуулах



```cmd

python -m pytest -v

```



Coverage:



```cmd

python -m pytest --cov=app --cov=exceptions --cov=services --cov=routes --cov=utils --cov=models --cov=database --cov-branch --cov-report=term-missing --cov-report=html

```



\## 11. Үр дүнгийн файлууд



\- results/pytest-results.txt

\- results/coverage-results.txt

\- results/environment.txt



\## 12. Дүгнэлт



Энэхүү лабораторийн ажлаар Flask системийн

алдаа боловсруулах механизм, custom exception,

API validation, SQLite өгөгдлийн сан,

logging болон автомат тестийг хэрэгжүүлсэн.



Нийт 33 автомат тест амжилттай ажиллаж,

кодын хамралт 97%-д хүрсэн.



Үлдсэн хоёр statement болон зарим нөхцөлт

салаалалт бүрэн тестлэгдээгүй байна.



Coverage өндөр байх нь систем бүрэн

алдаагүй гэсэн баталгаа биш боловч

бичсэн тестүүдийн хамрах хүрээг илэрхийлнэ.





