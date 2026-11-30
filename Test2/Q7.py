def read_blocklist(path):
    ips = set()
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line != "" and not line.startswith("#"):
                ips.add(line)
    return ips


print(read_blocklist("blocklist.txt"))

# Output:
# {'203.0.113.45', '198.51.100.7', '185.220.101.4', '192.0.2.99'}