import re


def to_iso_date(text):
    match = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", text)
    if match:
        day = match.group(1)
        month = match.group(2)
        year = match.group(3)
        return year + "-" + month + "-" + day
    return None


print(to_iso_date("03/11/2026"))
print(to_iso_date("2026-11-02"))
print(to_iso_date("3/11/2026"))

# Output:
# 2026-11-03
# None
# None