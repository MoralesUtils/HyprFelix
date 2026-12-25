#!/usr/bin/env python3
import html
import json
import subprocess
import time

MAX_LEN = 32  # 32 characters + icon and spacing = 35 total
ICON_FONT = "JetBrainsMono Nerd Font Propo"
ANIM_DURATION = 0.32  # Matches CSS transition duration in seconds


def fade_text(text, max_len):
    if len(text) <= max_len:
        return html.escape(text)

    # Keep the start sharp and gradually fade out the last 9 characters
    fade_len = 9
    visible = html.escape(text[:max_len - fade_len])
    fading_part = text[max_len - fade_len:max_len]
    alphas = ["90%", "78%", "65%", "52%", "40%", "28%", "18%", "9%", "3%"]

    faded_spans = "".join(
        f'<span alpha="{alpha}">{html.escape(char)}</span>'
        for char, alpha in zip(fading_part, alphas)
    )

    return visible + faded_spans


def build_payload(line):
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 4:
        return {"text": ""}

    status, artist, title, player = parts[:4]
    if not title or status == "Stopped":
        return {"text": ""}

    full = f"{title}  •  {artist}" if artist else title
    raw_icon = "" if status == "Paused" else ""
    icon = f'<span font_family="{ICON_FONT}">{raw_icon}</span>'

    return {
        "text": f"{icon}  {fade_text(full, MAX_LEN)}",
        "tooltip": f"Playing in {player}",
        "class": status.lower(),
    }


def emit(payload, last_output, last_text):
    empty_output = json.dumps({"text": ""})
    output = json.dumps(payload)

    if output == last_output:
        return last_output, last_text

    # Smooth collapse keeping the last visible text during the fade-out
    if output == empty_output and last_output not in (None, empty_output):
        print(json.dumps({"text": last_text, "class": "empty"}), flush=True)
        time.sleep(ANIM_DURATION)

    # Smooth expand animation when appearing from hidden state
    elif output != empty_output and last_output in (None, empty_output):
        print(json.dumps({"text": " ", "class": "empty"}), flush=True)
        time.sleep(0.03)

    print(output, flush=True)
    return output, payload.get("text", "")


def main():
    cmd = [
        "playerctl",
        "--follow",
        "metadata",
        "--format",
        "{{status}}\t{{artist}}\t{{title}}\t{{playerName}}",
    ]
    last_output = None
    last_text = ""

    while True:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True
        )
        try:
            for line in proc.stdout:
                last_output, last_text = emit(build_payload(line), last_output, last_text)
        finally:
            proc.wait()

        # Collapse smoothly when the player closes completely
        last_output, last_text = emit({"text": ""}, last_output, last_text)
        time.sleep(1)


if __name__ == "__main__":
    main()
