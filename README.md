# 🛡️ AI Face Liveness Detection (Anti-Spoofing)

### Description
Système d'authentification biométrique anti-fraude. Utilise **Mediapipe** et l'algorithme **EAR** pour détecter les clignotements d'yeux en temps réel. Capable de bloquer les tentatives d'usurpation par photo ou écran (spoofing) pour sécuriser l'accès de l'utilisateur.

---

##  Fonctionnalités
* **Détection du clignement** : Calcul précis via l'Eye Aspect Ratio (EAR).
* **Anti-Spoofing** : Bloque les photos statiques et les vidéos grâce à une analyse de fréquence et de profondeur.
* **Sécurité renforcée** : Exige 3 clignotements validés pour autoriser l'accès.
* **Interface Live** : Feedback visuel immédiat (EAR, compteur, statut).

##  Installation

1. Clonez le projet :
   ```bash
   git clone [https://github.com/ton-pseudo/anti-spoofing-auth.git](https://github.com/ton-pseudo/anti-spoofing-auth.git)
   cd anti-spoofing-auth