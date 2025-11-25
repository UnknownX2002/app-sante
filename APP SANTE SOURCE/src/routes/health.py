from flask import Blueprint, request, jsonify, session
from flask_cors import CORS
from src.AI import *
import os

health_bp = Blueprint('health', __name__)

@health_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user_id = data.get('id')
    password = data.get('password')
    user_type = data.get('user_type')
    
    if connect_user(user_id, password, user_type):
        session['user_id'] = user_id
        session['user_type'] = user_type
        return jsonify({'success': True, 'message': 'Connexion réussie'})
    else:
        return jsonify({'success': False, 'message': 'ID ou mot de passe incorrect'})

@health_bp.route('/logout', methods=['POST'])
def logout():
    user_type = session.get('user_type')
    if user_type:
        fichier_actif = f"data/{user_type}_actif.json"
        if os.path.exists(fichier_actif):
            os.remove(fichier_actif)
    session.clear()
    return jsonify({'success': True, 'message': 'Déconnexion réussie'})

@health_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        
        # Générer un ID patient
        patient_id = generer_id_patient()
        
        # Créer les données du patient
        new_patient = {
            patient_id: {
                "password": data.get('password'),
                "last_name": data.get('last_name'),
                "first_name": data.get('first_name'),
                "gender": data.get('gender'),
                "date_of_birth": data.get('date_of_birth'),
                "place_of_birth": data.get('place_of_birth'),
                "blood_group": data.get('blood_group'),
                "medical_history": data.get('medical_history'),
                "known_allergies": data.get('known_allergies'),
                "emergency_contact": data.get('emergency_contact')
            }
        }
        
        save_data("data/patients.json", new_patient)
        return jsonify({'success': True, 'message': f'Inscription réussie! Votre ID est {patient_id}', 'patient_id': patient_id})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Erreur lors de l\'inscription: {str(e)}'})

@health_bp.route('/patient/info', methods=['GET'])
def get_patient_info():
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        patients_data = read_json("data/patients.json")
        if user_id in patients_data:
            info = patients_data[user_id].copy()
            info.pop('password', None)
            return jsonify({'success': True, 'data': info})
        else:
            return jsonify({'success': False, 'message': 'Patient non trouvé'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/patient/appointments', methods=['GET'])
def get_patient_appointments():
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        rendezvous_data = read_json("data/rendezvous.json")
        appointments = [rdv for rdv in rendezvous_data if rdv.get("patient_ID") == user_id]
        return jsonify({'success': True, 'data': appointments})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/patient/vaccines', methods=['GET'])
def get_patient_vaccines():
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        vaccins_data = read_json("data/vaccins.json")
        vaccines = [vac for vac in vaccins_data if vac.get("patient_ID") == user_id]
        return jsonify({'success': True, 'data': vaccines})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/patient/exams', methods=['GET'])
def get_patient_exams():
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        examens_data = read_json("data/examens.json")
        exams = [exam for exam in examens_data if exam.get("patient_ID") == user_id]
        return jsonify({'success': True, 'data': exams})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/patient/consultations', methods=['GET'])
def get_patient_consultations():
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        consultations_data = read_json("data/consultations.json")
        consultations = [cons for cons in consultations_data if cons.get("id_patient") == user_id]
        return jsonify({'success': True, 'data': consultations})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/doctor/consultations', methods=['GET'])
def get_doctor_consultations():
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        consultations_data = read_json("data/consultations.json")
        consultations = [cons for cons in consultations_data if cons.get("id_Doctor") == user_id]
        return jsonify({'success': True, 'data': consultations})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/doctor/add_consultation', methods=['POST'])
def add_consultation():
    try:
        data = request.get_json()
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': 'Non connecté'})
        
        consultation = {
            "id_Doctor": user_id,
            "id_patient": data.get('patient_id'),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Diagnosis": data.get('diagnosis'),
            "medications": data.get('medications', [])
        }
        
        consultations = read_json("data/consultations.json")
        consultations.append(consultation)
        save_data("data/consultations.json", consultations)
        
        return jsonify({'success': True, 'message': 'Consultation ajoutée'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/doctor/prescribe_exam', methods=['POST'])
def prescribe_exam():
    try:
        data = request.get_json()
        
        examen = {
            "patient_ID": data.get('patient_id'),
            "type": data.get('exam_type'),
            "date": data.get('exam_date'),
            "comment": data.get('comment', '')
        }
        
        examens = read_json("data/examens.json")
        examens.append(examen)
        save_data("data/examens.json", examens)
        
        return jsonify({'success': True, 'message': 'Examen prescrit'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/doctor/add_vaccine', methods=['POST'])
def add_vaccine():
    try:
        data = request.get_json()
        
        vaccin = {
            "patient_ID": data.get('patient_id'),
            "name": data.get('vaccine_name'),
            "date": data.get('vaccine_date'),
            "comment": data.get('comment', '')
        }
        
        vaccins = read_json("data/vaccins.json")
        vaccins.append(vaccin)
        save_data("data/vaccins.json", vaccins)
        
        return jsonify({'success': True, 'message': 'Vaccin ajouté'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/doctor/schedule_appointment', methods=['POST'])
def schedule_appointment():
    try:
        data = request.get_json()
        
        rdv = {
            "patient_ID": data.get('patient_id'),
            "name": data.get('doctor_name'),
            "date": data.get('appointment_date'),
            "comment": data.get('comment', '')
        }
        
        rendezvous = read_json("data/rendezvous.json")
        if not isinstance(rendezvous, list):
            rendezvous = []
        
        rendezvous.append(rdv)
        save_data("data/rendezvous.json", rendezvous)
        
        return jsonify({'success': True, 'message': 'Rendez-vous programmé'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@health_bp.route('/ai/chat', methods=['POST'])
def ai_chat():
    try:
        data = request.get_json()
        user_message = data.get('message')
        
        prompt_systeme = (
            "Tu es une IA spécialisée dans la santé et le bien-être. "
            "Discute naturellement, sois bienveillante et ne propose jamais de médicaments. "
            "Tu peux suggérer du sport, des fruits ou légumes en fonction des symptômes."
        )
        
        messages = [prompt_systeme, f"Utilisateur : {user_message}"]
        response = generer_reponse_gemini(messages)
        
        return jsonify({'success': True, 'response': response})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Erreur IA: {str(e)}'})

