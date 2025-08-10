from yandex_music import ClientAsync
import asyncio
import os
import pygame
from dotenv import load_dotenv
import re

load_dotenv()


def stop_music():
    pygame.mixer.music.stop()
    pygame.mixer.quit()


async def play_mp3_async(path: str):
    def _play():
        pygame.mixer.init()
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()

    await asyncio.to_thread(_play)


async def main():
    token = os.environ.get("YANDEX_MUSIC_TOKEN")
    if not token:
        raise Exception("YANDEX_MUSIC_TOKEN не задан")

    downloads_folder = os.environ.get("DOWNLOADS_FOLDER", "downloads")
    os.makedirs(downloads_folder, exist_ok=True)

    client = ClientAsync(token)
    await client.init()
    track_id = input("Введите ID трека: ")

    tracks = await client.tracks(track_id)
    if len(tracks) == 0:
        print("Трек не найден")
        return
    track = tracks[0]
    print("🎶 Трек найден:", track.title, "-", ", ".join(track.artists_name()))
    lyrics_info = await track.get_lyrics_async("LRC")
    if not lyrics_info:
        print("Трек не имеет текста в нужном формате")
        return
    lyrics = await lyrics_info.fetch_lyrics_async()

    lines = re.findall(
        r"\[(?P<mins>\d\d):(?P<secs>\d\d).(?P<millis>\d\d)] (?P<text>.*)",
        lyrics,
    )

    filename = f"{track_id}-song.mp3"
    filename = os.path.join(downloads_folder, filename)
    if not os.path.exists(filename):
        await track.download_async(filename)

    try:
        print("Запускаю музыку...")
        await play_mp3_async(filename)
    except (KeyboardInterrupt, asyncio.CancelledError):
        print("Останавливаю музыку...")
        stop_music()

    first_line = lines[0]
    first_min, first_sec, first_millis, _ = first_line
    first_min, first_sec, first_millis = (
        int(first_min),
        int(first_sec),
        int(first_millis) * 10,
    )
    await asyncio.sleep(((first_min * 60 + first_sec) + first_millis / 1000))

    for i, line in enumerate(lines):
        mins, secs, millis, text = line
        mins, secs, millis = int(mins), int(secs), int(millis) * 10
        if i != len(lines) - 1:
            next_min, next_sec, next_millis, _ = lines[i + 1]
            next_min, next_sec, next_millis = (
                int(next_min),
                int(next_sec),
                int(next_millis) * 10,
            )
            duration = (
                (next_min * 60 + next_sec) * 1000
                + next_millis
                - (mins * 60 + secs) * 1000
                - millis
            )
        else:
            duration = 0

        # print(f"{mins:02d}:{secs:02d}.{millis:02d} ", end="", flush=True)
        printable_characters = []
        text: str
        for char in text:
            if char not in [
                " ",
                "!",
                ".",
                ",",
                ":",
                ";",
                "(",
                ")",
                "[",
                "]",
                "{",
                "}",
            ]:
                printable_characters.append(char)
            else:
                if printable_characters:
                    printable_characters[-1] += char
                else:
                    printable_characters.append(char)

        char_delay = (duration / 1000) / len(printable_characters)
        for char in printable_characters:
            print(char, end="", flush=True)
            await asyncio.sleep(char_delay)
        print()


if __name__ == "__main__":
    asyncio.run(main())
