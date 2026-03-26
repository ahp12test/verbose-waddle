# Fix the issue with Windows CRLF newlines vs Unix LF
# For this repo, as noted in memory:
# "When modifying HTML or static files using Python scripts in this repository, open files in binary mode (e.g., 'rb', 'wb') or explicitly manage line endings to preserve existing CRLF formatting and prevent noisy git diffs."

with open('index.html', 'rb') as f:
    content = f.read()

# Replace any plain \n with \r\n, but be careful not to replace \r\n with \r\r\n
content = content.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')

with open('index.html', 'wb') as f:
    f.write(content)

with open('ai-tinkering.html', 'rb') as f:
    content = f.read()

content = content.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')

with open('ai-tinkering.html', 'wb') as f:
    f.write(content)
