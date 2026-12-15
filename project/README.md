# Велопрокат в Вашингтоне

Вячеслав Борус, ЮФУ, DataSc101

В каком месяце было больше всего поездок? Как отличаются рабочие дни от выходных и праздников по среднему числу поездок и доле поездок без регистрации?

## Данные

Источник — [Bike Sharing Dataset](https://doi.org/10.24432/C5W894) из UCI. Автор набора — Hadi Fanaee-T (2013), лицензия [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Файл `day.csv` сохранён как [data/source.csv](data/source.csv) без изменения данных.

Одна строка — один день за 2011–2012 годы. В столбце `workingday` единица означает рабочий день, ноль — выходной или праздник. Программа считает долю поездок без регистрации за каждый день по формуле `100 * casual / cnt`, затем находит среднее по дням.

## Запуск

Открой PowerShell в папке `project`. Первая команда устанавливает библиотеки, вторая запускает анализ.

```powershell
py -m pip install -r requirements.txt
py src/analysis.py
```

Программа выводит ответы в терминал, записывает их в [answers.txt](results/answers.txt) и сохраняет четыре графика в [charts](charts/). Выводы собраны в [report.md](report.md).

Для просмотра [дашборда в DataLens](https://datalens.ru/ewo6qxu0lvjix-veloprokat-vashingtona) нужен аккаунт с доступом к воркбуку. В папке `dashboard` лежат [ссылка](dashboard/LINK.txt) и [снимок экрана](dashboard/dashboard.png).
