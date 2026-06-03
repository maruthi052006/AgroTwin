import re

css_path = 'static/css/style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Look for double semicolons
double_semis = [m.start() for m in re.finditer(r';;', content)]
if double_semis:
    print(f"Found double semicolons at: {double_semis}")

# Look for missing spaces in properties like a:b;c:d -> wait this is fine
# Look for unclosed braces?
open_braces = content.count('{')
close_braces = content.count('}')
if open_braces != close_braces:
    print(f"Brace mismatch: {open_braces} open, {close_braces} closed")

# Look for broken transitions or animations
broken_trans = [m.group() for m in re.finditer(r'transition:\s*[^;]*[^\w\s\-,.;].*?;', content)]
if broken_trans:
    print(f"Potentially broken transitions: {broken_trans}")

# Look for a;; like before
broken_a = [m.start() for m in re.finditer(r'[:\s]a;;', content)]
if broken_a:
    print(f"Found 'a;;' at: {broken_a}")
