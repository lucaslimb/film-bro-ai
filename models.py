from dataclasses import dataclass

@dataclass
class SubtitleEvent:
    start_ms: int
    end_ms: int
    text: str

from typing import List

@dataclass
class NarrativeState:
    tension_level: str
    character_dynamic: str
    active_themes: List[str]
    visual_style: str