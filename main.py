import os

LINE = "One star. No manual, teeth arrive in installments, and the knees expire long before the warranty."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)



