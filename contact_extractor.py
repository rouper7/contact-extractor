import re
import pyperclip

phone=re.compile(r"""
                 \d{3}-\d{3}-\d{4}|
                 
                 \(\d{3}\)\s?\d{3}-\d{4}|

                 \d{3}\.\d{3}\.\d{4}|

                 \d{3}\s\d{3}\s\d{4}
                
                 """,re.VERBOSE)

email=re.compile(r"[a-zA-Z0-9.-]+\@[a-zA-Z0-9.-]+\.(?:com|net|org)(?:\.\w{2,3})?")

text = pyperclip.paste()


emails = email.findall(text)
phones = phone.findall(text)

result = "Emails:\n" + "\n".join(emails)
result += "\nNumbers:\n" + "\n".join(phones)

print(result)