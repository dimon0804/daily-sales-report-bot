# Скрипт автоматического отчёта продаж в Telegram

## Описание

Скрипт раз в день в 19:00 читает Excel-файл `sales.xlsx`, суммирует продажи за сегодня, определяет топ-менеджера дня и отправляет отчёт в Telegram.

## Файлы проекта

| Файл | Назначение |
|------|------------|
| `report.py` | Основной скрипт |
| `.env` | Токен бота и Chat ID (секретно, не коммитить) |
| `requirements.txt` | Зависимости Python |
| `sales.xlsx` | Пример файла с тестовыми данными |
| `log.txt` | Лог-файл ошибок (создаётся автоматически) |

## Установка и настройка

### 1. Установите Python 3.8+

### 2. Установите зависимости

```cmd
pip install -r requirements.txt
```

### 3. Настройте Telegram-бота

1. Напишите [@BotFather](https://t.me/BotFather) в Telegram, создайте нового бота командой `/newbot`, получите токен.
2. Напишите [@userinfobot](https://t.me/userinfobot), получите ваш `chat_id` (или отправьте боту любое сообщение и откройте `https://api.telegram.org/bot<ВАШ_ТОКЕН>/getUpdates`).
3. Откройте `.env` и вставьте токен и chat_id:

```env
BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
CHAT_ID=123456789
```

### 4. Проверьте работу

```cmd
python report.py
```

## Настройка автоматического запуска в 19:00

### Вариант 1: Планировщик задач Windows (Task Scheduler)

1. Откройте **Task Scheduler** (`taskschd.msc`).
2. Нажмите **Create Task** (справа).
3. Вкладка **General**: имя — `DailySalesReport`.
4. Вкладка **Triggers**: **New...** → **Daily** → Start: `19:00`.
5. Вкладка **Actions**: **New...** → **Action**: `Start a program`:
   - **Program/script**: `C:\Users\<ВАШ_ПУТЬ>\python.exe`
   - **Arguments**: `report.py`
   - **Start in**: `C:\Users\Dmitry\Desktop\Vadik_tz`
6. Нажмите **OK**.

Готово. Скрипт будет запускаться ежедневно в 19:00.

### Вариант 2: Упрощённый (через один BAT-файл)

Создайте `run_report.bat`:

```bat
@echo off
cd /d "C:\Users\Dmitry\Desktop\Vadik_tz"
python report.py
```

И добавьте его в Task Scheduler, указав в качестве программы `run_report.bat`.

## Формат файла sales.xlsx

Excel-файл с одним листом и колонками:

| Дата | Сумма | Менеджер |
|------|-------|----------|
| 14.06.2026 | 45000 | Анна |
| 14.06.2026 | 32000 | Иван |

- **Дата** — строка в формате `ДД.ММ.ГГГГ`
- **Сумма** — число (рубли)
- **Менеджер** — текст (имя менеджера)

## Пример отчёта в Telegram

```
Дата: 13.06.2026
Продажи за сегодня: 45 000 ₽
Топ-менеджер дня: Анна (15 000 ₽)
```
