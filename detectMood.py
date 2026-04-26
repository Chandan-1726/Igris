import os 
import time


# Set environment variables BEFORE importing libraries that use TensorFlow
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress TensorFlow warnings
os.environ['TF_SUPPRESS_STD'] = '1'

import cv2
from deepface import DeepFace


def detect_and_return_mood():
    # 1. Camera Access
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Camera access nahi ho raha hai. Check karein ki koi aur app camera use toh nahi kar raha.")
        return "Camera_Error"

    print("--- Mood Detector Started ---")
    
    # Last detected mood store karne ke liye variable
    last_detected_mood = "Neutral"
    
    # DeepFace models ko load hone mein thoda time lagta hai
    print("Loading DeepFace model...")
    duration = 5  # seconds
    start_time = time.time()

    while True:

        

        if time.time() - start_time > duration:
            print("Mood detection time over.")
            break

        # Frame by Frame Capture
        ret, frame = cap.read()
        
        if not ret:
            print("Frame receive nahi hua.")
            break

        # DeepFace internally RGB/BGR mein bhi kaam karta hai, par hum face detection ko fast kar sakte hain.
        # DeepFace analysis ko BGR frame par hi karenge.
        try:
            # 2. Mood Analysis (Har 5th frame par analysis karein for better performance)
            # Har frame par analysis karna slow ho sakta hai.
            if cap.get(cv2.CAP_PROP_POS_FRAMES) % 5 == 0:
                
                # DeepFace analysis perform karta hai
                # actions=['emotion'] se sirf mood detect hoga
                # enforce_detection=False agar chehra poora clear nahi hai tab bhi try karega
                analysis_results = DeepFace.analyze(
                    frame, 
                    actions=['emotion', 'gender'], 
                    enforce_detection=False
                )
                
                # Agar koi result mila
                if analysis_results:
                    # DeepFace ek list return karta hai, hum pehle chehre ka result lenge
                    result = analysis_results[0]
                    emotion = result['dominant_emotion'].capitalize()
                    gender = result['dominant_gender'].capitalize()
                    last_detected_mood = {'emotion': emotion, 'gender': gender}
                    
        except Exception as e:
            print(f"Analysis Error: {e}")
            pass


    # Resources release karein
    cap.release()
    
    # 6. Final detected mood return karein
    return last_detected_mood

if __name__ == "__main__":
    print(detect_and_return_mood())