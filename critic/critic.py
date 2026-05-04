from ollama import chat


class CriticEngine:
    def generate_comment(
        self,
        movie_name,
        movie_context,
        timestamp,
        subtitle,
        visual_data,
        semantic_data
    ):
        prompt = f"""
    You are a film critic watching a movie in real time. Based on the given context, produce a brief, insightful comment about the current moment of the film.

    Your task:
    - comment only on the current moment
    - be brief
    - use cinematic language
    - avoid summarizing the scene

    Film context:
    Title: {movie_context["title"]}
    Director: {movie_context["director"]}
    Genres: {", ".join(movie_context["genres"])}
    Cast: {", ".join(movie_context["cast"])}
    Overview: {movie_context["overview"]}

    Current timestamp: {timestamp}
    Dialogue:
    {subtitle.text if subtitle else "No dialogue"}

    Visual data:
    Brightness: {visual_data["brightness"]}
    Contrast: {visual_data["contrast"]}
    Saturation: {visual_data["saturation"]}
    Color distribution: {visual_data["dominant_color"]}
    Edge density: {visual_data["edge_density"]}
    Symmetry score: {visual_data["symmetry_score"]}
    Motion energy: {visual_data["motion_energy"]}
    Faces in frame: {visual_data["face_count"]}
    Visual temperature: {visual_data["visual_temperature"]}

    Detected objects in scene:
    {', '.join(f"{o['label']} ({o['confidence']:.0%})" for o in semantic_data['detected_objects']) if semantic_data['detected_objects'] else 'none detected'}

    Generate ONE short comment in an opinionated tone.
    """

        response = chat(
            model="llama3:8b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]