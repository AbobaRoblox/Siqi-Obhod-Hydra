# Hydra Helper Bot

Telegram бот для раздачи Hydra Launcher и инструментов обхода замедлений.

## Требования

- Python 3.9+
- Telegram Bot Token (получить у [@BotFather](https://t.me/BotFather))

## Установка

### 1. Клонируйте или скачайте проект

```bash
cd "Obhod Hydra"
```

### 2. Создайте виртуальное окружение (рекомендуется)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

### 4. Настройте токен бота

Откройте `config.py` и замените `YOUR_BOT_TOKEN` на токен вашего бота:

```python
BOT_TOKEN = "1234567890:ABCdefGHIjklMNOpqrsTUVwxyz"
```

### 5. Добавьте файлы для раздачи

Поместите файлы в папку `files/`:

```
files/
├── hydra_launcher.exe    # Установщик Hydra Launcher
├── amnezia_wg.exe        # Установщик AmneziaWG
├── amnezia_config.conf   # Конфиг для AmneziaWG
└── zapret.zip            # Архив с Zapret
```

### 6. Запустите бота

```bash
python bot.py
```

## Структура проекта

```
Obhod Hydra/
├── bot.py              # Основной файл бота
├── config.py           # Конфигурация (токен)
├── requirements.txt    # Зависимости Python
├── README.md           # Этот файл
└── files/              # Папка с файлами для раздачи
    ├── hydra_launcher.exe
    ├── amnezia_wg.exe
    ├── amnezia_config.conf
    └── zapret.zip
```

## Функционал бота

### Главное меню
- **Скачать Hydra Launcher** - отправляет установщик игрового лаунчера
- **Обходы замедления** - подменю с инструментами обхода
- **Инструкция** - подробные инструкции по установке

### Обходы замедления
- **AmneziaWG** - VPN-протокол с маскировкой трафика (отправляет программу + конфиг)
- **Zapret** - DPI bypass без VPN

---

## Инструкции по установке обходов

### AmneziaWG

1. Скачайте оба файла через бота (программа + конфиг)
2. Установите `AmneziaWG.exe`
3. Запустите программу
4. Нажмите **"Импорт туннелей из файла"** или **"Добавить туннель" → "Импорт из файла"**
5. Выберите скачанный файл `amnezia_config.conf`
6. Нажмите **"Подключить"**
7. Готово! Иконка в трее должна стать зелёной

**Возможные проблемы:**
- Если не подключается - попробуйте перезагрузить компьютер
- Если конфиг не импортируется - проверьте, что файл не повреждён
- Антивирус может блокировать - добавьте в исключения

### Zapret

1. Скачайте `zapret.zip` через бота
2. Распакуйте архив в любую папку
3. Запустите исполняемый файл **от имени администратора**
4. Следуйте инструкции в `README.txt` внутри архива
5. Перезапустите браузер

**Возможные проблемы:**
- Требуются права администратора
- Антивирус может ругаться - это нормально, добавьте в исключения
- Если не работает - попробуйте другой режим работы

### Hydra Launcher

1. Скачайте `hydra_launcher.exe` через бота
2. Запустите установщик
3. Следуйте инструкциям установки
4. Запустите Hydra Launcher
5. Наслаждайтесь играми!

---

## Команды бота

| Команда | Описание |
|---------|----------|
| `/start` | Главное меню |
| `/help`  | Справка по боту |

---

## Развёртывание на сервере

### Systemd (Linux)

Создайте файл `/etc/systemd/system/hydra-bot.service`:

```ini
[Unit]
Description=Hydra Helper Telegram Bot
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/bot
ExecStart=/path/to/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Запуск:
```bash
sudo systemctl daemon-reload
sudo systemctl enable hydra-bot
sudo systemctl start hydra-bot
```

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "bot.py"]
```

---

## Лицензия

Проект предоставляется "как есть" для образовательных целей.
