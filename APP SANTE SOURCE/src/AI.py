import os
from datetime import datetime

import json
import random
import string

from datetime import datetime
from dotenv import load_dotenv
import google.generativeai as genai



load_dotenv()

# Configuration de l'API Gemini
genai.configure(api_key=os.getenv("AIzaSyAB20rn83TbAET-LS7WAN5kms4E8k95bC0"))
model = genai.GenerativeModel("models/gemini-2.0-flash")

def generer_reponse_gemini(messages):
    try:
        prompt = "\n".join(messages)
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f" Erreur Gemini : {e}"

def lancer_lia_sante_gemini():
    print("Votre assistant de Santé vous écoute. Tapez 'exit' pour quitter.\n")

    prompt_systeme = (
        "Tu es une IA spécialisée dans la santé et le bien-être. "
        "Discute naturellement, sois bienveillante et ne propose jamais de médicaments. "
        "Tu peux suggérer du sport, des fruits ou légumes en fonction des symptômes."
    )

    historique = [prompt_systeme]

    while True:
        user_input = input("\nVous : ")
        if user_input.lower() == "exit":
            print("À bientôt !")
            break

        historique.append(f"Utilisateur : {user_input}")
        reponse = generer_reponse_gemini(historique)
        print("LIA :", reponse)
        historique.append(f"LIA : {reponse}")
#pour obtenir et verifier le mot de passe
def verify_password():
    while True:
        password = input("Enter your password: ")

        if len(password) < 8:
            print("Password too short (minimum 8 characters)")

        elif not any(char.isupper() for char in password):
            print("Password must contain at least one uppercase letter")

        elif not any(char.isdigit() for char in password):
            print("Password must contain at least one digit")

        else:
            confirmation = input("Please confirm your password: ")
            if confirmation == password:
                print("Password accepted ")
                return password
                break
            else:
                print("Confirmation does not match ")


#pour obtenier et verifier ID
def verify_ID():
    while True:
        ID = input("Enter your ID: ")

        if len(ID) != 6:
            print(" ID must be exactly 6 characters.")
        elif not any(char.isupper() for char in ID):
            print(" ID must contain at least one uppercase letter.")
        elif not any(char.isdigit() for char in ID):
            print(" ID must contain at least one digit.")
        else:
            print(" ID accepted.")
            return ID

#pour obtenir le donnée personelles du patient
def get_perso_data():
    last_name = input("Your last name: ")
    first_name = input("Your first name: ")
    gender = input("Your gender (Male/Female): ")
    date_of_birth = verify_birth_date("birth")
    place_of_birth = input("Your place of birth: ")
    blood_group = input("Your blood group (Example: O+, A-, AB+): ")
    medical_history = input("Your past health issues (e.g., asthma, diabetes): ")
    known_allergies = input("Your allergies (e.g., meds, food): ")
    emergency_contact = input("Emergency contact name and phone number: ")

    personal_data = {
        "last_name": last_name,
        "first_name": first_name,
        "gender": gender,
        "date_of_birth": date_of_birth,
        "place_of_birth": place_of_birth,
        "blood_group": blood_group,
        "medical_history": medical_history,
        "known_allergies": known_allergies,
        "emergency_contact": emergency_contact
    }

    return personal_data

#pour authentification de la date
def verify_birth_date(type):
    while True:
        date_input = input(f"Your date of {type} (Format: DD-MM-YYYY): ")
        try:
            date = datetime.strptime(date_input, "%d-%m-%Y")
            return date_input
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY.")



#-------- PARTIE INSCRIPTION ------ 

#inscription
def inscrire_patient():
    ID = generer_id_patient()
    print(f"Generated ID for the patient: {ID}")

    if os.path.exists("data/patients.json"):
        patients_data = read_json("data/patients.json")
        if ID in patients_data:
            print("This ID is already in use. Please choose another one.")
            return

    password = verify_password()
    perso_data = get_perso_data()

    new_patient = {
        ID: {
            "password": password,
            **perso_data
        }
    }

    save_data("data/patients.json", new_patient)
    print(f"Registration successful for {perso_data['first_name']}! Your ID is {ID}")


#-------- PARTIE connexion ------ 

def connect_user(ID, password, user_type):
    fichier_data = f"{user_type}s.json"           # patients.json ou medecins.json
    fichier_actif = f"{user_type}_actif.json"     # patient_actif.json ou medecin_actif.json

    try:
        user_data = read_json(f"data/{fichier_data}")
    except FileNotFoundError:
        print(f"The file {fichier_data} was not found.")
        return False

    if not id_existe(ID, user_data):
        print("ID was not found.")
        return False

    if not password_correct(ID, password, user_data):
        print("Incorrect password.")
        return False

    with open(f"data/{fichier_actif}", "w", encoding="utf-8") as f:
        json.dump({"id": ID, **user_data[ID]}, f, indent=4, ensure_ascii=False)

    prenom = user_data[ID].get("first_name") or user_data[ID].get("prenom") or "Doctor"
    print(f"Login successful. Welcome, {prenom}!")

    return True


#-------- PARTIE DEconnexion ------ 

#fonction de deconnexion
def deconnecter_user (user_type):
    fichier = f"{user_type}s.json"
    if os.path.exists(fichier):
        with open(fichier, "w", encoding="utf-8") as f:
            f.write("{}")  
        print("Logout successful.")
    else:
        print("No patient is currently logged in.")


def generer_id_patient():
    lettres = ''.join(random.choices(string.ascii_uppercase, k=2))
    chiffres = ''.join(random.choices(string.digits, k=4))
    return lettres + chiffres
#se connecter aux comptes patients
def acceder_dossier_patient():
    ID = input("Enter the patient's ID : ")
    password = input("Enter the password: ")
    connect_user(ID , password, "patient")


#pour ajouter et save consultation

def ajouter_consultation():
    id_medecin = get_actif_id("data/medecin_actif.json")
    id_patient = input("the patient's ID : ")
    patients = read_json("data/patients.json")

    if id_patient not in patients:
        print("Patient not found")
        return

    diagnostic = input("Diagnosis: ")
    medicaments = input("Prescribed medications (separated by commas): ").split(",")

    consultation = {
        "id_Doctor": id_medecin,
        "id_patient": id_patient,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Diagnosis": diagnostic,
        "medications": [m.strip() for m in medicaments]
    }

    consultations = read_json("data/consultations.json")
    consultations.append(consultation)
    save_data("data/consultations.json", consultations)

    print("Consultation recorded.")

# programmer examen

def prescrire_examen():
    id_patient = input("patient's ID : ")
    patients = read_json("data/patients.json")
    if id_patient not in patients:
        print("Patient not found.")
        return

    type_examen = input("Type of exam : ")
    date_examen = verify_birth_date("exam")
    commentaire = input("Comment (optional) : ")

    examen = {
        "patient_ID": id_patient,
        "type": type_examen,
        "date": date_examen,
        "comment": commentaire
    }

    examens = read_json("data/examens.json")
    examens.append(examen)
    save_data("data/examens.json", examens)

    print("Exam prescribed successfully.")

# ajouter vaccin

def ajouter_vaccin():
    id_patient = input("patient's ID : ")
    patients = read_json("data/patients.json")
    if id_patient not in patients:
        print("Patient not found ")
        return

    nom_vaccin = input("Name of the vaccine: ")
    date_vaccin = verify_birth_date("vaccine")
    commentaire = input("Comment (optional) : ")

    vaccin = {
        "patient_ID": id_patient,
        "name": nom_vaccin,
        "date": date_vaccin,
        "comment": commentaire
    }

    vaccins = read_json("data/vaccins.json")
    vaccins.append(vaccin)
    save_data("data/vaccins.json", vaccins)

    print("Vaccine added.")

def programmer_rendez_vous():
    id_patient = input("Patient's ID: ")
    patients = read_json("data/patients.json")

    if id_patient not in patients:
        print("Patient not found.")
        return

    appointment_name = input("Doctor's name : ")
    date_rdv = verify_birth_date("appointment")
    commentaire = input("Comment (optional): ")

    rdv = {
        "patient_ID": id_patient,
        "name": appointment_name,
        "date": date_rdv,
        "comment": commentaire
    }

    rendezvous = read_json("data/rendezvous.json")
    if not isinstance(rendezvous, list):
        rendezvous = []

    rendezvous.append(rdv)
    save_data("data/rendezvous.json", rendezvous)

    print("Appointment successfully scheduled!")


#pour sauvegarder un fichier sans ecraser
def save_data(file_name, new_data):
    if os.path.exists(file_name):
        with open(file_name, "r", encoding='utf-8') as f:
            try:
                existing_data = json.load(f)
            except json.JSONDecodeError:
                existing_data = {}
    else:
        existing_data = {}

    if isinstance(existing_data, dict) and isinstance(new_data, dict):
        existing_data.update(new_data)
    else:

        if isinstance(existing_data, list) and isinstance(new_data, list):
            existing_data.extend(new_data)


    with open(file_name, "w", encoding='utf-8') as f:
        json.dump(existing_data, f, indent=4, ensure_ascii=False)


# lire ou charger un fichier json
def read_json(file_name):
    if not os.path.exists(file_name):
        return {} if file_name.endswith('patients.json') or file_name.endswith('medecins.json') else []

    with open(file_name, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {} if file_name.endswith('patients.json') or file_name.endswith('medecins.json') else []

#afficher les donnée d'un fichier json
def print_data(data):
    print(json.dumps(data, indent=4, ensure_ascii=False))


#Verifie si ID est correct
def id_existe(id, data):
    return id in data

  #Verifie si password est correct
def password_correct(id_patient, password, patients_data):
    return patients_data[id_patient]["password"] == password

  #Verifie si password est correct
def password_existe(password, patients_data):
    for infos in patients_data.values():
        if infos ["password"] == password:
            return password
    return False

# Retourne uniquement l'ID du patient ou du médecin actif
def get_actif_id(nom_fichier):
    if os.path.exists(nom_fichier):
        with open(nom_fichier, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                return data.get("id")
            except json.JSONDecodeError:
                return None
    return None

# voir afficher info
def get_info(info_type,user_type,user):
    id = get_actif_id(f"data/{user_type}_actif.json")
    info_data = read_json(f"data/{info_type}.json")
    trouve = False

    for info in info_data:
        if info[f"id_{user}"] == id:
            trouve = True
            for clé, valeur in info.items():
                 print(f"{clé.capitalize()} : {valeur}")
            print()
    if not trouve:
        print("No data found.")


def afficher_infos_personnelles():
    try:
        with open("data/patient_actif.json", "r", encoding="utf-8") as f:
            actif = json.load(f)
        ID = actif["id"]  

        with open("data/patients.json", "r", encoding="utf-8") as f:
            patients = json.load(f)

        if ID in patients:
            infos = patients[ID].copy()
            infos.pop("password", None)

            print("\n--- Personal Information ---")
            for key, value in infos.items():
                print(f"{key.replace('_', ' ').capitalize()}: {value}")
        else:
            print("Patient not found.")
    except FileNotFoundError:
        print("No active patient or file not found.")
    except KeyError:
        print("Invalid data format in patient_actif.json.")

def afficher_infos_personnelles():
    patients_data = read_json("data/patients.json")
    id_actif = get_actif_id("data/patient_actif.json")

    if not id_actif or id_actif not in patients_data:
        print("No active patient or ID not found.")
        return

    infos = patients_data[id_actif]
    print("\n--- Personal Information ---")
    for cle, valeur in infos.items():
        if cle != "password":
            print(f"{cle.replace('_', ' ').capitalize()} : {valeur}")

def voir_mes_rendezvous():
    id = get_actif_id("data/patient_actif.json")
    rendezvous_data = read_json("data/rendezvous.json")
    trouve = False

    for rdv in rendezvous_data:
        if rdv["patient_ID"] == id:
            trouve = True
            for clé, valeur in rdv.items():
                print(f"{clé.capitalize()} : {valeur}")
            print()
    if not trouve:
        print("No appointments found.")

def voir_mes_vaccins():
    id = get_actif_id("data/patient_actif.json")
    vaccins_data = read_json("data/vaccins.json")
    trouve = False

    for vac in vaccins_data:
        if vac["patient_ID"] == id:
            trouve = True
            for clé, valeur in vac.items():
                print(f"{clé.capitalize()} : {valeur}")
            print()
    if not trouve:
        print("No vaccines found.")

def voir_mes_examens():
    id = get_actif_id("data/patient_actif.json")
    examens_data = read_json("data/examens.json")
    trouve = False

    for exam in examens_data:
        if exam.get("patient_ID") == id:
            trouve = True
            for clé, valeur in exam.items():
                print(f"{clé.replace('_', ' ').capitalize()} : {valeur}")
            print()
    if not trouve:
        print("No exams found.")

def voir_historique():
    id = get_actif_id("data/patient_actif.json")
    historique_data = read_json("data/consultations.json")
    trouve = False

    for his in historique_data:
        if his["patient_ID"] == id:
            trouve = True
            for clé, valeur in his.items():
                print(f"{clé.capitalize()} : {valeur}")
            print()
    if not trouve:
        print("No history found.")

