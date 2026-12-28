import os

MESSAGE = "Please use the splatter guard for your 2:30 leftovers; if you don’t, I’ll quietly clean it, then tell everyone I’m fine."

if not (1 <= len(MESSAGE) <= 160) or "\n" in MESSAGE or "\r" in MESSAGE:
    raise ValueError("MESSAGE must be one line between 1 and 160 characters")

print(MESSAGE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(MESSAGE)
