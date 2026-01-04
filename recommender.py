def recommend_music(emotion):
    if emotion in ['Angry', 'Sad', 'Fear']:
        return "Soft instrumental / Piano music"
    elif emotion == 'Happy':
        return "Upbeat focus music"
    elif emotion == 'Neutral':
        return "Lo-fi beats"
    elif emotion == 'Surprise':
        return "Light instrumental music"
    else:
        return "Ambient study music"
