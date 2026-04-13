import pandas as pd

data = pd.read_csv("data.csv")

# удаляем строки с зарплатой < 1000
filtered = data[data["salary"] >= 1000]

# создаем новую колонку 
filtered["tax"] = filtered["salary"] * 0.2

# сортировка 
filtered = filtered.sort_values(by="salary", ascending = False)

filtered.to_csv("final.csv", index = False)

print(filtered)