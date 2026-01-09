"""
Telegram бот для раздачи Hydra Launcher и обходов замедления
Использует python-telegram-bot v20+
"""

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)
from config import BOT_TOKEN, FILES_DIR

# Настройка логирования
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==================== ТЕКСТЫ СООБЩЕНИЙ ====================

WELCOME_MESSAGE = """
🎮 *Добро пожаловать в Hydra Helper Bot\!*

Этот бот поможет вам:
• Скачать *Hydra Launcher* для игр
• Получить инструменты для *обхода замедлений*
• Узнать как всё настроить

⬇️ *Выберите нужный раздел:*
"""

INSTRUCTION_MESSAGE = """
📖 *ИНСТРУКЦИЯ ПО УСТАНОВКЕ*

━━━━━━━━━━━━━━━━━━━━━━

🎮 *Hydra Launcher:*
1\\. Скачайте `HydraInstaller\\.exe`
2\\. Запустите установщик
3\\. Следуйте инструкциям установки
4\\. Готово\\! Запускайте и играйте

━━━━━━━━━━━━━━━━━━━━━━

🔐 *AmneziaWG:*
1\\. Скачайте `amneziawg\\.msi` и конфиг
2\\. Установите программу AmneziaWG
3\\. Откройте программу
4\\. Нажмите *"Импорт туннелей из файла"*
5\\. Выберите скачанный `\\.conf` файл
6\\. Нажмите *"Подключить"*

━━━━━━━━━━━━━━━━━━━━━━

⚡ *Zapret:*
1\\. Скачайте и распакуйте `zapret\\.zip`
2\\. Запустите от имени администратора
3\\. Тестируйте каждый файл, пока не заработает
4\\. Перезагрузите браузер

━━━━━━━━━━━━━━━━━━━━━━

❓ *Проблемы?* Попробуйте:
• Отключить антивирус
• Запустить от имени администратора
• Перезагрузить компьютер
"""

BYPASS_MENU_MESSAGE = """
🔓 *Обходы замедления*

Выберите способ обхода:

• *AmneziaWG* \\- VPN\\-протокол с маскировкой
• *Zapret* \\- DPI обход без VPN

⬇️ *Выберите вариант:*
"""

# ==================== КЛАВИАТУРЫ ====================

def get_main_keyboard() -> InlineKeyboardMarkup:
    """Создаёт главное меню"""
    keyboard = [
        [InlineKeyboardButton("📥 Скачать Hydra Launcher", callback_data="download_hydra")],
        [InlineKeyboardButton("🔓 Обходы замедления", callback_data="bypass_menu")],
        [InlineKeyboardButton("ℹ️ Инструкция", callback_data="instruction")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_bypass_keyboard() -> InlineKeyboardMarkup:
    """Создаёт меню обходов замедления"""
    keyboard = [
        [InlineKeyboardButton("🛡️ AMNEZIA WG", callback_data="download_amnezia")],
        [InlineKeyboardButton("⚡ Zapret", callback_data="download_zapret")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_to_main")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_back_keyboard() -> InlineKeyboardMarkup:
    """Создаёт кнопку возврата в главное меню"""
    keyboard = [
        [InlineKeyboardButton("⬅️ В главное меню", callback_data="back_to_main")],
    ]
    return InlineKeyboardMarkup(keyboard)


# ==================== ОБРАБОТЧИКИ КОМАНД ====================

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start - отправляет приветствие и главное меню"""
    await update.message.reply_text(
        WELCOME_MESSAGE,
        parse_mode="MarkdownV2",
        reply_markup=get_main_keyboard()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /help"""
    help_text = """
🤖 *Команды бота:*

/start \\- Главное меню
/help \\- Эта справка

Используйте кнопки для навигации\\!
"""
    await update.message.reply_text(
        help_text,
        parse_mode="MarkdownV2",
        reply_markup=get_main_keyboard()
    )


# ==================== ОБРАБОТЧИКИ CALLBACK ====================

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Главный обработчик нажатий на inline-кнопки"""
    query = update.callback_query
    await query.answer()  # Отвечаем на callback чтобы убрать "часики"

    callback_data = query.data

    # Маршрутизация по callback_data
    if callback_data == "download_hydra":
        await send_hydra(query, context)
    elif callback_data == "bypass_menu":
        await show_bypass_menu(query)
    elif callback_data == "instruction":
        await show_instruction(query)
    elif callback_data == "download_amnezia":
        await send_amnezia(query, context)
    elif callback_data == "download_zapret":
        await send_zapret(query, context)
    elif callback_data == "back_to_main":
        await back_to_main(query)


async def show_bypass_menu(query) -> None:
    """Показывает меню обходов замедления"""
    await query.edit_message_text(
        BYPASS_MENU_MESSAGE,
        parse_mode="MarkdownV2",
        reply_markup=get_bypass_keyboard()
    )


async def show_instruction(query) -> None:
    """Показывает инструкцию"""
    await query.edit_message_text(
        INSTRUCTION_MESSAGE,
        parse_mode="MarkdownV2",
        reply_markup=get_back_keyboard()
    )


async def back_to_main(query) -> None:
    """Возврат в главное меню"""
    await query.edit_message_text(
        WELCOME_MESSAGE,
        parse_mode="MarkdownV2",
        reply_markup=get_main_keyboard()
    )


# ==================== ОТПРАВКА ФАЙЛОВ ====================

async def send_hydra(query, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет файл Hydra Launcher"""
    file_path = os.path.join(FILES_DIR, "HydraInstaller.exe")

    # Уведомляем пользователя
    await query.edit_message_text(
        "⏳ *Загрузка файла\\.\\.\\.*\n\nПожалуйста, подождите",
        parse_mode="MarkdownV2"
    )

    try:
        # Проверяем существование файла
        if not os.path.exists(file_path):
            await query.message.reply_text(
                "❌ *Ошибка:* Файл не найден на сервере\\.\n"
                "Обратитесь к администратору\\.",
                parse_mode="MarkdownV2",
                reply_markup=get_back_keyboard()
            )
            return

        # Отправляем файл
        with open(file_path, "rb") as file:
            await context.bot.send_document(
                chat_id=query.message.chat_id,
                document=file,
                filename="HydraInstaller.exe",
                caption="🎮 *Hydra Launcher*\n\n"
                        "Установите и наслаждайтесь играми\\!",
                parse_mode="MarkdownV2"
            )

        # Показываем главное меню после отправки
        await query.message.reply_text(
            "✅ *Файл отправлен\\!*\n\n"
            "Выберите следующее действие:",
            parse_mode="MarkdownV2",
            reply_markup=get_main_keyboard()
        )

    except Exception as e:
        logger.error(f"Ошибка отправки Hydra: {e}")
        await query.message.reply_text(
            f"❌ *Ошибка при отправке файла*\n\n`{str(e)}`",
            parse_mode="MarkdownV2",
            reply_markup=get_back_keyboard()
        )


async def send_amnezia(query, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет файлы AmneziaWG (программа + конфиг)"""
    exe_path = os.path.join(FILES_DIR, "amneziawg.msi")
    conf_path = os.path.join(FILES_DIR, "WARP2149900.conf")

    # Уведомляем пользователя
    await query.edit_message_text(
        "⏳ *Загрузка файлов\\.\\.\\.*\n\n"
        "Отправляю программу и конфиг",
        parse_mode="MarkdownV2"
    )

    try:
        files_sent = 0

        # Отправляем программу AmneziaWG
        if os.path.exists(exe_path):
            with open(exe_path, "rb") as file:
                await context.bot.send_document(
                    chat_id=query.message.chat_id,
                    document=file,
                    filename="amneziawg.msi",
                    caption="🛡️ *AmneziaWG \\- Установщик*\n\n"
                            "1️⃣ Установите эту программу",
                    parse_mode="MarkdownV2"
                )
            files_sent += 1
        else:
            await query.message.reply_text(
                "⚠️ Файл `amneziawg\\.msi` не найден",
                parse_mode="MarkdownV2"
            )

        # Отправляем конфиг файл
        if os.path.exists(conf_path):
            with open(conf_path, "rb") as file:
                await context.bot.send_document(
                    chat_id=query.message.chat_id,
                    document=file,
                    filename="WARP2149900.conf",
                    caption="📄 *Конфигурационный файл*\n\n"
                            "2️⃣ Импортируйте этот конфиг в программу",
                    parse_mode="MarkdownV2"
                )
            files_sent += 1
        else:
            await query.message.reply_text(
                "⚠️ Файл `WARP2149900\\.conf` не найден",
                parse_mode="MarkdownV2"
            )

        # Итоговое сообщение
        if files_sent == 2:
            await query.message.reply_text(
                "✅ *Все файлы отправлены\\!*\n\n"
                "📋 *Как установить:*\n"
                "1\\. Установите `amneziawg\\.msi`\n"
                "2\\. Откройте программу AmneziaWG\n"
                "3\\. Импортируйте конфиг файл\n"
                "4\\. Нажмите *Подключить*",
                parse_mode="MarkdownV2",
                reply_markup=get_main_keyboard()
            )
        elif files_sent > 0:
            await query.message.reply_text(
                "⚠️ *Отправлены не все файлы*\n"
                "Обратитесь к администратору",
                parse_mode="MarkdownV2",
                reply_markup=get_main_keyboard()
            )
        else:
            await query.message.reply_text(
                "❌ *Файлы не найдены на сервере*",
                parse_mode="MarkdownV2",
                reply_markup=get_back_keyboard()
            )

    except Exception as e:
        logger.error(f"Ошибка отправки Amnezia: {e}")
        await query.message.reply_text(
            f"❌ *Ошибка при отправке файлов*\n\n`{str(e)}`",
            parse_mode="MarkdownV2",
            reply_markup=get_back_keyboard()
        )


async def send_zapret(query, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет архив Zapret"""
    file_path = os.path.join(FILES_DIR, "zapret.zip")

    # Уведомляем пользователя
    await query.edit_message_text(
        "⏳ *Загрузка архива\\.\\.\\.*\n\nПожалуйста, подождите",
        parse_mode="MarkdownV2"
    )

    try:
        # Проверяем существование файла
        if not os.path.exists(file_path):
            await query.message.reply_text(
                "❌ *Ошибка:* Архив не найден на сервере\\.\n"
                "Обратитесь к администратору\\.",
                parse_mode="MarkdownV2",
                reply_markup=get_back_keyboard()
            )
            return

        # Отправляем архив
        with open(file_path, "rb") as file:
            await context.bot.send_document(
                chat_id=query.message.chat_id,
                document=file,
                filename="zapret.zip",
                caption="⚡ *Zapret \\- DPI Bypass*\n\n"
                        "📋 *Инструкция:*\n"
                        "1\\. Распакуйте архив\n"
                        "2\\. Запустите от имени администратора\n"
                        "3\\. Тестируйте каждый файл, пока не заработает",
                parse_mode="MarkdownV2"
            )

        # Показываем главное меню после отправки
        await query.message.reply_text(
            "✅ *Архив отправлен\\!*\n\n"
            "Выберите следующее действие:",
            parse_mode="MarkdownV2",
            reply_markup=get_main_keyboard()
        )

    except Exception as e:
        logger.error(f"Ошибка отправки Zapret: {e}")
        await query.message.reply_text(
            f"❌ *Ошибка при отправке файла*\n\n`{str(e)}`",
            parse_mode="MarkdownV2",
            reply_markup=get_back_keyboard()
        )


# ==================== ОБРАБОТКА ОШИБОК ====================

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок"""
    logger.error(f"Ошибка: {context.error}")

    # Пытаемся уведомить пользователя
    try:
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "❌ Произошла ошибка\\. Попробуйте позже\\.",
                parse_mode="MarkdownV2",
                reply_markup=get_main_keyboard()
            )
    except Exception as e:
        logger.error(f"Не удалось отправить сообщение об ошибке: {e}")


# ==================== ЗАПУСК БОТА ====================

def main() -> None:
    """Главная функция запуска бота"""
    # Проверяем токен
    if BOT_TOKEN == "YOUR_BOT_TOKEN":
        print("❌ ОШИБКА: Укажите токен бота в файле config.py")
        print("   Получить токен можно у @BotFather в Telegram")
        return

    # Проверяем папку с файлами
    if not os.path.exists(FILES_DIR):
        os.makedirs(FILES_DIR)
        print(f"📁 Создана папка '{FILES_DIR}' для файлов")
        print("   Добавьте туда файлы для раздачи:")
        print("   - hydra_launcher.exe")
        print("   - amnezia_wg.exe")
        print("   - amnezia_config.conf")
        print("   - zapret.zip")

    print("🚀 Запуск бота...")

    # Создаём приложение
    application = Application.builder().token(BOT_TOKEN).build()

    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))

    # Регистрируем обработчик callback-кнопок
    application.add_handler(CallbackQueryHandler(button_callback))

    # Регистрируем обработчик ошибок
    application.add_error_handler(error_handler)

    print("✅ Бот запущен и готов к работе!")
    print("   Нажмите Ctrl+C для остановки")

    # Запускаем бота
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
