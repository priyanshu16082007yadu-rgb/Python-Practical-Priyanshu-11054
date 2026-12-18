import re
from collections import Counter
from datetime import datetime

# Step 1: Generate sample server log file using write mode
logs = [
    "2026-12-18 09:00:01 INFO Server started successfully",
    "2026-12-18 09:01:15 INFO User login successful",
    "2026-12-18 09:02:10 WARNING High memory usage detected",
    "2026-12-18 09:03:25 ERROR Database connection failed",
    "2026-12-18 09:04:30 INFO Database connection restored",
    "2026-12-18 09:05:45 DEBUG Checking server status",
    "2026-12-18 09:06:50 INFO User logout successful",
    "2026-12-18 09:07:55 ERROR File not found",
    "2026-12-18 09:08:10 WARNING CPU usage is high",
    "2026-12-18 09:09:20 INFO Backup started",
    "2026-12-18 09:10:30 INFO Backup completed",
    "2026-12-18 09:11:40 DEBUG Checking database status",
    "2026-12-18 09:12:50 ERROR Network connection lost",
    "2026-12-18 09:13:55 INFO Network connection restored",
    "2026-12-18 09:14:15 WARNING Disk space is low",
    "2026-12-18 09:15:25 INFO Server running normally",
    "2026-12-18 09:16:35 CRITICAL Server overheating detected",
    "2026-12-18 09:17:45 INFO Server cooling started",
    "2026-12-18 09:18:55 DEBUG System check completed",
    "2026-12-18 09:19:10 INFO Server shutdown completed"
]

with open("server.log", "w") as file:
    file.write("\n".join(logs))


# Step 2: Read and analyze log file
with open("server.log", "r") as file:
    lines = file.readlines()

total_lines = len(lines)
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0,
    "DEBUG": 0,
    "CRITICAL": 0
}

all_words = []

for line in lines:
    words = re.findall(r"[A-Za-z]+", line)

    total_words += len(words)
    total_characters += len(line)

    all_words.extend(words)

    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1


# Step 3: Find top 5 frequent words
word_count = Counter(word.lower() for word in all_words)

top_words = word_count.most_common(5)


# Step 4: Generate report using write mode
with open("report.txt", "w") as file:

    file.write("========== SERVER LOG ANALYSIS REPORT ==========\n\n")

    file.write(f"Total Lines      : {total_lines}\n")
    file.write(f"Total Words      : {total_words}\n")
    file.write(f"Total Characters : {total_characters}\n\n")

    file.write("Severity Level Count:\n")

    for severity, count in severity_count.items():
        file.write(f"{severity}: {count}\n")

    file.write("\nTop 5 Most Frequent Words:\n")

    for word, count in top_words:
        file.write(f"{word}: {count}\n")

    file.write("\n===============================================\n")


# Step 5: Append execution timestamp using append mode
with open("audit.txt", "a") as file:
    file.write(
        f"Program executed at: {datetime.now()}\n"
    )


print("Log analysis completed successfully!")
print("Check report.txt for the report.")
print("Check audit.txt for execution history.")