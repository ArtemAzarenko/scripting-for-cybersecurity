import re


def find_ips(text):
    pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
    return re.findall(pattern, text)


print(find_ips("Blocked 203.0.113.45 and 10.0.0.5, allowed 192.168.1.10."))
print(find_ips("no addresses here"))

# Output:
# ['203.0.113.45', '10.0.0.5', '192.168.1.10']
# []