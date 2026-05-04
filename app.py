import time
from pathlib import Path

from player.player import FilmPlayer
from player.timeline import TimelineController
from player.controls import ControlManager
from analysis.subtitles import SubtitleManager
from analysis.vision import VisionManager
from analysis.scene import SceneDetector
from analysis.semantic_vision import SemanticVision
from critic.decision import DecisionEngine
from critic.critic import CriticEngine
from critic.context import MovieContextEngine


def ms_to_hmsstring(ms):
    """Convert milliseconds to hh:mm:ss format"""
    total_seconds = ms // 1000
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

VIDEO_PATH = "media/thief.mp4"
SUBTITLE_PATH = "media/thief.srt"

movie_name = Path(VIDEO_PATH).stem


def main():
    player = FilmPlayer(VIDEO_PATH)
    timeline = TimelineController(player)
    subtitles = SubtitleManager(SUBTITLE_PATH)
    vision = VisionManager(VIDEO_PATH)
    scene_detector = SceneDetector()
    decision_engine = DecisionEngine()
    critic_engine = CriticEngine()
    semantic_vision = SemanticVision()
    context_engine = MovieContextEngine()
    movie_context = context_engine.get_movie_context(movie_name)
    control_manager = ControlManager()

    print(f"Loaded movie context for '{movie_name}':")
    print(f"Title: {movie_context['title']}")
    print(f"Director: {movie_context['director']}")

    player.play()

    last_sub = None

    while True:
        control_action = control_manager.handle_input(player)

        if control_action in ["forward", "backward"]:
            scene_detector.reset()

        if control_action == "quit":
            break

        if player.is_playing():
            current_time = timeline.get_current_timestamp()

            current_sub = subtitles.get_current_subtitle(current_time)

            if current_sub and current_sub != last_sub:
                last_sub = current_sub

            frame = vision.get_frame_at(current_time)

            if frame is not None:
                # análise visual
                visual_data = vision.analyze_frame(frame)

                # detecção semântica de objetos
                semantic_data = semantic_vision.analyze(frame)

                # detecção de mudança de cena
                scene_changed, scene_score = (
                    scene_detector.detect_scene_change(frame)
                )

                # decisão de comentar
                decision = decision_engine.should_comment(
                    timestamp_ms=current_time,
                    subtitle=current_sub,
                    visual_data=visual_data,
                    scene_changed=scene_changed
                )

                if decision["should_comment"]:
                    timestamp_str = ms_to_hmsstring(current_time)
                    comment = critic_engine.generate_comment(
                        movie_name=movie_name,
                        movie_context=movie_context,
                        timestamp=timestamp_str,
                        subtitle=current_sub,
                        visual_data=visual_data,
                        semantic_data=semantic_data
                    )

                    print("\n[FILMBRO COMMENT]")
                    print(comment)
                    print("=" * 50)

        time.sleep(1)


if __name__ == "__main__":
    main()