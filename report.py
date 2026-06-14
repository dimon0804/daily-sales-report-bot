import asyncio
import os
import sys
import logging
from datetime import datetime, date

from dotenv import load_dotenv
import pandas as pd
from telegram import Bot
from telegram.error import TelegramError

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    logging.error("BOT_TOKEN или CHAT_ID не заданы в .env")
    sys.exit(1)

LOG_FILE = "log.txt"
SALES_FILE = "sales.xlsx"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.ERROR,
    encoding="utf-8",
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%d.%m.%Y %H:%M:%S",
)


async def send_telegram_message(text: str) -> None:
    bot = Bot(token=BOT_TOKEN)
    try:
        await bot.send_message(chat_id=CHAT_ID, text=text)
    except TelegramError:
        logging.exception("Ошибка отправки сообщения в Telegram")


def format_amount(amount: float) -> str:
    return f"{amount:,.0f}".replace(",", " ") + " ₽"


async def generate_report() -> None:
    today = date.today()
    today_str = today.strftime("%d.%m.%Y")

    if not os.path.exists(SALES_FILE):
        msg = "Ошибка: файл sales.xlsx не найден"
        logging.error(msg)
        await send_telegram_message(msg)
        return

    try:
        df = pd.read_excel(SALES_FILE)
    except Exception:
        msg = "Ошибка: не удалось прочитать файл sales.xlsx"
        logging.exception(msg)
        await send_telegram_message(msg)
        return

    required_cols = {"Дата", "Сумма", "Менеджер"}
    missing = required_cols - set(df.columns)
    if missing:
        msg = f"Ошибка: в файле отсутствуют колонки: {', '.join(missing)}"
        logging.error(msg)
        await send_telegram_message(msg)
        return

    df["Дата"] = pd.to_datetime(df["Дата"], format="%d.%m.%Y", dayfirst=True, errors="coerce")
    df = df.dropna(subset=["Дата"])
    today_data = df[df["Дата"].dt.date == today]

    if today_data.empty:
        msg = "За сегодня продаж нет"
        await send_telegram_message(msg)
        logging.info("За сегодня продаж нет")
        return

    total_sales = today_data["Сумма"].sum()

    manager_totals = today_data.groupby("Менеджер")["Сумма"].sum()
    top_manager = manager_totals.idxmax()
    top_amount = manager_totals.max()

    report = (
        f"Дата: {today_str}\n"
        f"Продажи за сегодня: {format_amount(total_sales)}\n"
        f"Топ-менеджер дня: {top_manager} ({format_amount(top_amount)})"
    )

    await send_telegram_message(report)
    logging.info("Отчёт успешно отправлен")


def main():
    try:
        asyncio.run(generate_report())
    except Exception:
        logging.exception("Критическая ошибка при выполнении скрипта")
        sys.exit(1)


if __name__ == "__main__":
    main()
