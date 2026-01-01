import cv2
from src.liveness import LivenessDetector

def main():
    cap = cv2.VideoCapture(0)
    detector = LivenessDetector()
    
    blink_count = 0
    consecutive_frames = 0 # Variable déplacée ICI
    # On monte à 3 clignotements pour une sécurité maximale
    REQUIRED_BLINKS = 3 

    print("🛡️ Système Anti-Fraude Activé")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break

        frame = cv2.flip(frame, 1)
        is_closed, current_ear = detector.check_liveness(frame)

        # --- LOGIQUE ANTI-FRAUDE AMÉLIORÉE ---
        if is_closed:
            consecutive_frames += 1
        else:
            # On ne compte le clignotement que s'il a duré entre 2 et 10 frames
            # (Trop court = bruit numérique, Trop long = yeux fermés volontairement)
            if 2 <= consecutive_frames <= 10:
                blink_count += 1
            consecutive_frames = 0

        # --- AFFICHAGE ---
        # Accès validé seulement si on atteint le nombre requis
        if blink_count >= REQUIRED_BLINKS:
            status = "ACCES VALIDE : HUMAIN"
            color = (0, 255, 0)
        else:
            status = f"SCAN: {blink_count}/{REQUIRED_BLINKS} CLIGNOTEMENTS"
            color = (0, 0, 255)
        
        # Interface utilisateur
        cv2.rectangle(frame, (10, 10), (480, 120), (0, 0, 0), -1)
        cv2.putText(frame, f"EAR: {current_ear:.2f}", (20, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Seuil: {detector.EAR_THRESHOLD}", (200, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 1)
        cv2.putText(frame, status, (20, 100), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        cv2.imshow("Anti-Spoofing Authentication", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()