import matplotlib as mlt
import matplotlib.pyplot as plt
import docx
import re
import pandas as pd
from collections import Counter
doc = docx.Document("lion.docx")
text = []
# Извлечение текста
for paragraph in doc.paragraphs:
    text.append(paragraph.text)
full_text = ' '.join(text)
words = re.findall(r'\b\w+\b', full_text.lower())
# Частота слов
wordc = Counter(words)
# Количество слов
wordt = sum(wordc.values())
# DataFrame частот слов
df_words = pd.DataFrame(wordc.items(), columns=['Слово', 'Частота'])
df_words['Процент'] = (df_words['Частота'] / wordt) * 100
print(df_words)
# Сохранение частот слов в CSV файл
output_file_words = 'word_frequency.csv'
df_words.to_csv(output_file_words, index=False, encoding='utf-8')
print(f'Результаты частоты слов сохранены в файл: {output_file_words}')
letters = re.findall(r'[а-яА-ЯёЁ]', full_text.lower())
# Частота букв
lettersc = Counter(letters)
# DataFrame частот букв
df_letters = pd.DataFrame(lettersc.items(), columns=['Буква', 'Частота'])
letterst = sum(lettersc.values())
df_letters['Процент'] = (df_letters['Частота'] / letterst) * 100
# Построение гистограммы
plt.figure(figsize=(10, 6))
plt.bar(df_letters['Буква'], df_letters['Частота'], color='red')
plt.title('Частота встречаемости букв')
plt.xlabel('Буквы')
plt.ylabel('Частота')
plt.xticks(rotation=45)
plt.grid(axis='y')
# Отображаем гистограмму
plt.tight_layout()
plt.show()
