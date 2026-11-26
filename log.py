logs = {
    "2026-10-15 08:30:12": "INFO User login successful",
    "2026-10-15 08:32:45": "WARNING Multiple login attempts detected",
    "2026-10-15 08:35:10": "ERROR Failed to connect to database",
    "2026-10-15 08:36:22": "INFO Database connection restored",
    "2026-10-15 08:40:05": "CRITICAL Server CPU usage above 98%",
    "2026-10-15 08:42:18": "ERROR Authentication failed for user admin",
    "2026-10-15 08:45:30": "INFO User logged out",
    "2026-10-15 08:47:55": "WARNING Disk space below 15%",
    "2026-10-15 08:50:01": "ERROR File not found: config.json",
    "2026-10-15 08:52:40": "CRITICAL Unauthorized access detected",
    "2026-10-15 08:55:12": "INFO Backup completed successfully",
    "2026-10-15 08:57:33": "WARNING Failed login attempts from one IP",
    "2026-10-15 09:00:00": "ERROR Network connection timeout",
    "2026-10-15 09:02:15": "INFO System health check passed",
    "2026-10-15 09:05:47": "CRITICAL Database server is unavailable"
}

collection = {}

for item in logs.values():
    level = item.split()[0]
    if level in collection:
        collection[level] += 1
    else:   
        collection[level] = 1


print(collection)
