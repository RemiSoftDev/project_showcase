# Backend project structure

```
📦app
 ┣ 📂api
 ┃ ┣ 📜admin.py
 ┃ ┣ 📜items.py
 ┃ ┣ 📜partners.py
 ┃ ┣ 📜webhooks.py
 ┃ ┗ 📜__init__.py
 ┣ 📂db
 ┃ ┣ 📜database.py
 ┃ ┗ 📜__init__.py
 ┣ 📂models
 ┃ ┣ 📜analytics.py
 ┃ ┣ 📜item.py
 ┃ ┣ 📜subscription.py
 ┃ ┣ 📜user.py
 ┃ ┗ 📜__init__.py
 ┣ 📂schemas
 ┃ ┣ 📜admin.py
 ┃ ┣ 📜common.py
 ┃ ┣ 📜item.py
 ┃ ┣ 📜partner.py
 ┃ ┗ 📜__init__.py
 ┣ 📂services
 ┃ ┣ 📜ai_service.py
 ┃ ┣ 📜image_processing.py
 ┃ ┣ 📜integration_service.py
 ┃ ┣ 📜payment_service.py
 ┃ ┣ 📜translation.py
 ┃ ┗ 📜__init__.py
 ┣ 📜config.py
 ┣ 📜dependencies.py
 ┗ 📜exceptions.py
 ```