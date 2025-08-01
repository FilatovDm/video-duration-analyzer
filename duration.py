import os
from moviepy import VideoFileClip
from datetime import timedelta


def get_video_duration(video_path):
    """Получить длительность видеофайла в секундах"""
    try:
        with VideoFileClip(video_path) as video:
            return video.duration
    except:
        print(f"Ошибка при обработке файла: {video_path}")
        return 0


def scan_directory_for_videos(root_dir):
    """Рекурсивно сканирует директорию и суммирует длительность всех видеофайлов"""
    total_duration = 0
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv']

    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if os.path.splitext(file)[1].lower() in video_extensions:
                video_path = os.path.join(root, file)
                duration = get_video_duration(video_path)
                total_duration += duration
                print(f"Обработан файл: {video_path} - {timedelta(seconds=int(duration))}")

    return total_duration


def main():
    # Предполагаемая структура папок:
    # ./Модуль 1/Подмодуль 1/Урок 1/video.mp4
    # ./Модуль 2/Подмодуль 1/Урок 1/video.mp4
    # и т.д.

    base_dir = input("Введите путь к базовой директории с модулями: ").strip()

    if not os.path.isdir(base_dir):
        print("Указанная директория не существует!")
        return

    total_duration = scan_directory_for_videos(base_dir)

    print("\n" + "=" * 50)
    print(f"Общая длительность всех видео: {timedelta(seconds=int(total_duration))}")
    print(f"Всего часов: {total_duration / 3600:.2f}")
    print("=" * 50)


if __name__ == "__main__":
    main()