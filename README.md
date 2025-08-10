# music-text

Программа, позволяющая проигрывать музыку с [Яндекс.Музыки](music.yandex.ru) с текстом в темпе песни.
При разработке использовался `uv`, но можно запустить и с `pip` или `venv`.

> [!CAUTION]
> Я не несу ответственности за проблемы с аккаунтом из-за использования моей программы.

## Запуск

При разработке использовался `uv`, но можно запустить и с `pip` или `venv`.

1. Создать виртуальное окружение:
  `python3 -m venv venv`
2. Активировать виртуальное окружение:
  `source venv/bin/activate`
3. Установить зависимости:
  `pip install -r requirements.txt`
4. Заполнить файл `.env`:
  `cp .env.example .env`
  Способы получения токена Яндекс.Музыки для получения текста и скачивания песен [тут](https://yandex-music.readthedocs.io/en/main/token.html).
5. Запустить:
  `python main.py`

## Стэк

- Pygame
- [Yandex Music API](https://github.com/MarshalX/yandex-music-api)
- asyncio
