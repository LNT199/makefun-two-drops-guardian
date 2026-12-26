entry = "Congratulations to whoever left two drops: you are now their legal guardian. Custody is weekdays, refills are yours, and Brenda from HR has already updated the rota."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
