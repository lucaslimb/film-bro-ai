import pysrt
import re
from models import SubtitleEvent

class SubtitleManager:
    def __init__(self, subtitle_path: str):
        self.subtitles = []
        self.load_subtitles(subtitle_path)

    def load_subtitles(self, subtitle_path: str):
        subs = pysrt.open(subtitle_path)

        for sub in subs:
            clean_text = re.sub(r"<[^>]+>", "", sub.text)
            clean_text = clean_text.replace("\n", " ").strip()

            self.subtitles.append(
                SubtitleEvent(
                    start_ms=sub.start.ordinal,
                    end_ms=sub.end.ordinal,
                    text=clean_text
                )
            )

    def get_current_subtitle(self, current_time_ms: int):
        for sub in self.subtitles:
            if sub.start_ms <= current_time_ms <= sub.end_ms:
                return sub

        return None