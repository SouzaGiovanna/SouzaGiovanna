from datetime import datetime
import re

# Data de início: 16/10/2021
start_date = datetime(2021, 10, 16)
today = datetime.now()

# Calcula os anos completos
years = today.year - start_date.year
if (today.month, today.day) < (start_date.month, start_date.day):
    years -= 1

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

# Substitui apenas o número entre os marcadores
new_content = re.sub(
    r"<!--XP_START-->.*?<!--XP_END-->",
    f"<!--XP_START-->{years}<!--XP_END-->",
    content,
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(new_content)
