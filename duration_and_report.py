import os
from moviepy import VideoFileClip
from datetime import timedelta
import pandas as pd


def get_video_duration(video_path):
    """Получить длительность видеофайла в секундах"""
    try:
        with VideoFileClip(video_path) as video:
            return video.duration
    except Exception as e:
        print(f"Ошибка при обработке файла {video_path}: {str(e)}")
        return 0


def scan_directory_for_videos(root_dir):
    """Рекурсивно сканирует директорию и возвращает список видео с метаданными"""
    video_data = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv']

    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if os.path.splitext(file)[1].lower() in video_extensions:
                video_path = os.path.join(root, file)
                duration = get_video_duration(video_path)

                # Разбираем путь на компоненты
                path_parts = os.path.normpath(video_path).split(os.sep)

                video_data.append({
                    'Модуль': path_parts[-3] if len(path_parts) >= 3 else '',
                    'Подмодуль': path_parts[-2] if len(path_parts) >= 2 else '',
                    'Урок': path_parts[-1] if len(path_parts) >= 1 else '',
                    'Полный путь': video_path,
                    'Длительность (сек)': duration,
                    'Длительность (ЧЧ:ММ:СС)': str(timedelta(seconds=int(duration))),
                    'Просмотрено': 'Нет'  # Колонка для ручного заполнения
                })

    return video_data


def save_to_excel(data, output_file):
    """Сохраняет данные в Excel файл"""
    df = pd.DataFrame(data)

    # Упорядочиваем колонки
    columns = ['Модуль', 'Подмодуль', 'Урок', 'Длительность (ЧЧ:ММ:СС)',
               'Длительность (сек)', 'Полный путь', 'Просмотрено']

    df = df[columns]
    df.to_excel(output_file, index=False)
    print(f"\nДанные сохранены в файл: {output_file}")


def save_to_csv(data, output_file):
    """Сохраняет данные в CSV файл"""
    df = pd.DataFrame(data)
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"\nДанные сохранены в файл: {output_file}")


def main():
    base_dir = input("Введите путь к базовой директории с модулями: ").strip()

    if not os.path.isdir(base_dir):
        print("Указанная директория не существует!")
        return

    video_data = scan_directory_for_videos(base_dir)

    if not video_data:
        print("Видеофайлы не найдены!")
        return

    # Создаем отчет
    output_dir = os.path.join(base_dir, "Video_Reports")
    os.makedirs(output_dir, exist_ok=True)

    excel_file = os.path.join(output_dir, "video_duration_report.xlsx")
    csv_file = os.path.join(output_dir, "video_duration_report.csv")

    save_to_excel(video_data, excel_file)
    save_to_csv(video_data, csv_file)

    # Выводим сводную информацию
    total_duration = sum(item['Длительность (сек)'] for item in video_data)
    print("\n" + "=" * 50)
    print(f"Общая длительность всех видео: {timedelta(seconds=int(total_duration))}")
    print(f"Всего видеофайлов: {len(video_data)}")
    print(f"Всего часов: {total_duration / 3600:.2f}")
    print("=" * 50)


if __name__ == "__main__":
    main()