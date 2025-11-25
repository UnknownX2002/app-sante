import os
import json

def get_data_path(filename):
    """Retourne le chemin absolu vers les fichiers de données"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, 'data')
    
    # Créer le dossier data s'il n'existe pas
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    
    return os.path.join(data_dir, filename)

def read_json_file(filename):
    """Lit un fichier JSON et retourne les données"""
    filepath = get_data_path(filename)
    
    # Créer le fichier s'il n'existe pas
    if not os.path.exists(filepath):
        default_data = get_default_data(filename)
        write_json_file(filename, default_data)
        return default_data
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        # Si le fichier est corrompu, le recréer
        default_data = get_default_data(filename)
        write_json_file(filename, default_data)
        return default_data

def write_json_file(filename, data):
    """Écrit des données dans un fichier JSON"""
    filepath = get_data_path(filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def get_default_data(filename):
    """Retourne les données par défaut pour chaque fichier"""
    defaults = {
        'patients.json': {'patients': [], 'next_id': 1},
        'doctors.json': {'doctors': [], 'next_id': 1},
        'consultations.json': {'consultations': []},
        'appointments.json': {'appointments': []},
        'vaccines.json': {'vaccines': []},
        'exams.json': {'exams': []}
    }
    return defaults.get(filename, {})