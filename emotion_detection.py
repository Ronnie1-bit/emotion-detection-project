import requests
import json

def emotion_detector(text_to_analyze):
    """
    Analyzes the emotion of the provided text using IBM Watson NLP API.
    Handles blank inputs and connection timeouts gracefully.
    """
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }

    # Task 7: Handle blank input
    if not text_to_analyze.strip():
        return {
            'anger': None, 'disgust': None, 'fear': None, 
            'joy': None, 'sadness': None, 'dominant_emotion': None
        }

    try:
        # Added timeout to prevent the server from hanging
        response = requests.post(url, json=myobj, headers=header, timeout=10)
        
        # Task 7: Handle bad requests (like empty strings that get past the strip check)
        if response.status_code == 400:
            return {
                'anger': None, 'disgust': None, 'fear': None, 
                'joy': None, 'sadness': None, 'dominant_emotion': None
            }

        # Parse the JSON response
        formatted_response = json.loads(response.text)
        
        # Extract the emotion scores
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        anger_score = emotions['anger']
        disgust_score = emotions['disgust']
        fear_score = emotions['fear']
        joy_score = emotions['joy']
        sadness_score = emotions['sadness']

        # Find the dominant emotion
        emotion_list = {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score
        }
        dominant_emotion = max(emotion_list, key=emotion_list.get)

        return {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score,
            'dominant_emotion': dominant_emotion
        }

    except (requests.exceptions.RequestException, KeyError, IndexError):
        # Fallback for connection errors or unexpected API response format
        return {
            'anger': None, 'disgust': None, 'fear': None, 
            'joy': None, 'sadness': None, 'dominant_emotion': None
        }