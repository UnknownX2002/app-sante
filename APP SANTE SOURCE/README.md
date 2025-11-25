# Dossier Médical Numérique - Interface Flask

## Description
Interface web professionnelle pour le système de dossier médical numérique, développée avec Flask et des couleurs adaptées au domaine sanitaire.

## Fonctionnalités

### Pour les Patients
- Inscription avec génération automatique d'ID
- Connexion sécurisée
- Consultation des informations personnelles
- Visualisation des rendez-vous
- Historique des vaccins
- Suivi des examens médicaux
- Historique des consultations
- Assistant IA santé intégré

### Pour les Médecins
- Connexion sécurisée
- Consultation de l'historique des consultations
- Ajout de nouvelles consultations
- Prescription d'examens médicaux
- Ajout de vaccins
- Programmation de rendez-vous

## Installation

1. Créer un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

3. Configurer l'API Gemini (optionnel pour l'IA) :
Créer un fichier `.env` avec :
```
GOOGLE_API_KEY=votre_clé_api_gemini
```

4. Lancer l'application :
```bash
python src/main.py
```

L'application sera accessible sur http://localhost:5001

## Structure du Projet

```
health_record_app/
├── src/
│   ├── main.py              # Point d'entrée Flask
│   ├── AI.py                # Fonctions métier originales
│   ├── routes/
│   │   └── health.py        # Routes API pour l'application santé
│   ├── static/
│   │   ├── index.html       # Interface utilisateur
│   │   ├── styles.css       # Styles avec couleurs sanitaires
│   │   └── script.js        # Logique JavaScript
│   └── models/              # Modèles de base de données
├── data/                    # Fichiers JSON de données
│   ├── patients.json        # Données des patients
│   ├── medecins.json        # Données des médecins
│   ├── consultations.json   # Historique des consultations
│   ├── examens.json         # Examens prescrits
│   ├── vaccins.json         # Historique des vaccins
│   └── rendezvous.json      # Rendez-vous programmés
└── requirements.txt         # Dépendances Python
```

## Comptes de Test

### Médecin
- ID: DR1234
- Mot de passe: Doctor123

### Patient
Utilisez la fonction d'inscription pour créer un nouveau compte patient.

## Couleurs et Design

L'interface utilise une palette de couleurs professionnelles adaptées au domaine sanitaire :
- Bleu médical principal (#2c5aa0)
- Bleu-vert apaisant (#4a90a4)
- Bleu ciel doux (#87ceeb)
- Couleurs d'état (vert, jaune, rouge) pour les notifications

## Sécurité

- Validation des mots de passe (minimum 8 caractères, 1 majuscule, 1 chiffre)
- Gestion des sessions utilisateur
- Séparation des rôles patient/médecin
- Stockage sécurisé des données

## Technologies Utilisées

- **Backend**: Flask, Python
- **Frontend**: HTML5, CSS3, JavaScript
- **IA**: Google Gemini API
- **Stockage**: JSON (peut être migré vers une base de données)
- **Styling**: CSS personnalisé avec variables CSS

## Notes de Développement

- L'application est configurée pour écouter sur toutes les interfaces (0.0.0.0)
- CORS est activé pour permettre les requêtes cross-origin
- Mode debug activé pour le développement
- Structure modulaire pour faciliter la maintenance

## Support

Pour toute question ou problème, veuillez consulter la documentation ou contacter l'équipe de développement.

