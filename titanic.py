import pandas as pd
import matplotlib.pyplot as plt
# Чтение
path = 'titanic.parquet'  
df = pd.read_parquet(path)
print(df.head())
# Сохранение файла в формате .csv
csv = 'titanic.csv'
df.to_csv(csv, index=False, encoding='utf-8')
print(f'Файл: {csv}')
# Чтение данных из файла .csv
df = pd.read_csv(csv)
# Группируем данные по классу билета и считаем количество выживших и не выживших
sc = df.groupby(['Pclass', 'Survived']).size().unstack(fill_value=0)
# Вычисляем проценты выживания для каждого класса
survival_percentage = sc.div(sc.sum(axis=1), axis=0) * 100
# Создаем гистограмму
survival_percentage.plot(kind='bar', stacked=True, color=['blue','orange'],figsize=(10, 6))
plt.title('Выживаемость пассажиров Титаника')
plt.xlabel('Класс билета')
plt.xticks(rotation=0)
plt.legend(['Не выжили', 'Выжили'])
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x:.0f}%'))
plt.ylim(0, 100)
# Отображаем гистограмму
plt.tight_layout()
plt.show()