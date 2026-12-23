import sys

data = sys.stdin.buffer.read()
out = []
append = out.append
if len(data) < 20000:
    letters = [bytes((i,)) for i in range(256)]
    i = 0
    end = len(data)
    while i < end:
        c = data[i]
        if c < 97 or c > 122:
            break
        i += 1
        n = 0
        while i < end and 48 <= data[i] <= 57:
            n = n * 10 + data[i] - 48
            i += 1
        append(letters[c] * n)
else:
    import re
    letters = [bytes((i,)) for i in range(256)]
    chars = data.translate(None, b"0123456789\r\n")
    counts = re.findall(rb"\d+", data)
    for c, n in zip(chars, counts):
        append(letters[c] * int(n))
sys.stdout.buffer.write(b"".join(out) + b"\n")
