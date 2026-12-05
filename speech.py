import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

# --- ДАННЫЕ ИГРЫ ---
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце","дом"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый","язык"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение","изменение"]
}

translate_dict = {
    "кот": "cat", "собака": "dog", "яблоко": "apple", "молоко": "milk", "солнце": "sun","дом":"home",
    "банан": "banana", "школа": "school", "друг": "friend", "окно": "window", "жёлтый": "yellow","язык":"language",
    "технология": "technology", "университет": "university", "информация": "information",
    "произношение": "pronunciation", "воображение": "imagination","изменение":"change"
}

# --- ФУНКЦИИ ---

def recognize_speech(duration, sample_rate, language):
    """Записывает аудио и пытается распознать речь через Google."""
    print("Говори...")
    recording = sd.rec(int(duration * sample_rate), 
                       samplerate=sample_rate, 
                       channels=1, 
                       dtype="int16")
    sd.wait()  # Ждем окончания записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio, language=language)
        print(f"Вы сказали: {text}")
        return text.lower().strip()

    except sr.UnknownValueError:
        print("Не удалось распознать речь")
        return ""
    except sr.RequestError as e:
        print(f"Ошибка сервиса: {e}")
        return None
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return None

def play_game():
    translator = Translator()
    score = 0
    lives = 3
    sample_rate = 44100
    duration = 5

    print("--- ИГРА: СЛОВАРЬ ДЛЯ ЗАПОМИНАНИЯ ---")
    print("Правильный ответ: +1 балл")
    print("Неправильный ответ: -1 жизнь")

    level_input = input("Выберите уровень ( easy /  medium /  hard): ").strip().lower()
    if level_input not in words_by_level:
        print("Такого уровня нет, играем на easy!")
        level_input = "easy"

    current_words = words_by_level[level_input]

    while lives > 0:
        word = random.choice(current_words)
        expected = translate_dict.get(word, "").lower()

        print(f"СЛОВО: {word.upper()}")
        print("Скажите перевод на английский!")

        user_speech = recognize_speech(duration, sample_rate, "en-US")

        if user_speech is None:
            print("Ошибка связи. Проверьте интернет.")
            break

        if user_speech == expected:
            score += 1
            print(f"Верно! Ваш счёт: {score}")
        else:
            lives -= 1
            print(f"Неправильно. Правильный ответ: {expected}")
            print(f"У вас осталось жизней: {lives}")

        if lives == 0:
            print("--- ИГРА ОКОНЧЕНА ---")
            print(f"Ваш итоговый счёт: {score}")
            break
        cont = input("Продолжить? (да/нет): ").lower()
        if cont != "да":
            break

if __name__ == "__main__":
    play_game()
