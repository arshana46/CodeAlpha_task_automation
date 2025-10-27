import re

# Create a sample text file (input.txt)
sample_text = """Team,  
Please find below the updated contact list:  
- Marketing: john.doe@company.com  
- Sales: emily.roberts@company.com  
- Support: helpdesk@company.com  
For any HR-related queries, reach out to hr@company.com.  
Thanks,  
Admin
"""

# Write the sample text into a file
with open("input.txt", "w") as f:
    f.write(sample_text)

# Now read the text file
with open("input.txt", "r") as file:
    text = file.read()

# Extract all email addresses using regex
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

# Remove duplicates (optional)
emails = list(set(emails))

# Save extracted emails into another file
with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print(f"✅ Extracted {len(emails)} email addresses and saved to emails.txt")
