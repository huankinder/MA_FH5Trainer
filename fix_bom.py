with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'rb') as f:
    content = f.read()

bom = b'\xef\xbb\xbf'
if content.startswith(b'using System.Threading;\n' + bom):
    content = bom + b'using System.Threading;\n' + content[len(b'using System.Threading;\n') + len(bom):]
elif content.startswith(bom + b'using System.Threading;\n'):
    pass # Already fine
else:
    # Remove any internal BOMs just in case
    content = content.replace(bom, b'')
    content = bom + content

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'wb') as f:
    f.write(content)
