# main.py
from AI import  get_info, get_actif_id,afficher_infos_personnelles,connect_user, inscrire_patient,lancer_lia_sante_gemini

from AI import (
    voir_mes_rendezvous,
    voir_mes_vaccins,
    voir_mes_examens,

)
from AI import (
    acceder_dossier_patient,
    ajouter_consultation,
    prescrire_examen,
    ajouter_vaccin,
    programmer_rendez_vous,
)
import os

def menu_patient():
    while True:
        print("\n--- PATIENT MENU ---")
        print("1. My appointments")
        print("2. My vaccinations")
        print("3. My exams")
        print("4. My consultation history")
        print("5. My personal information")
        print("6. Log out")
        print("0. Exit")


        choix = input("Choix : ")
        if choix == "1":
            voir_mes_rendezvous()
        elif choix == "2":
            voir_mes_vaccins()
        elif choix == "3":
            voir_mes_examens()
        elif choix == "4":
            get_info("consultations","patient","patient")
        elif choix == "5":
            afficher_infos_personnelles()
        elif choix == "6":
            os.remove("data/patient_actif.json")
            print("Déconnecté.")
            break
        elif choix == "0":
            exit()
        else:
            print("Choix invalide.")

def menu_medecin():
    while True:
        print("\n--- DOCTOR MENU ---")
        print("1. View my consultation history")
        print("2. Access a patient's record")
        print("3. New consultation")
        print("4. Prescribe exams")
        print("5. New vaccination")
        print("6. Schedule appointment")
        print("7. Log out")
        print("0. Exit")


        choix = input("Choix : ")
        if choix == "1":
            get_info("consultations","Doctor","Doctor")
        elif choix == "2":
            ID = input("ID Patient : ")
            mdp = input("password : ")
            if connect_user(ID, mdp, "patient"):
                menu_patient()
        elif choix == "3":
            ajouter_consultation()
        elif choix == "4":
            prescrire_examen()
        elif choix == "5":
            ajouter_vaccin()
        elif choix == "6":
            programmer_rendez_vous()
        elif choix == "7":
            os.remove("data/medecin_actif.json")
            print("logout ! ")
            break
        elif choix == "0":
            exit()
        else:
            print("invalid choice.")


def main():
    while True:
        print("\n=== DIGITAL HEALTH RECORD ===")
        print("1. Patient Login")
        print("2. Doctor Login")
        print("3. Patient Registration")
        print("4. AI")
        print("0. Exit")

        choix = input("Choix : ")

        if choix == "1":
            ID = input("ID Patient : ")
            mdp = input("password : ")
            if connect_user(ID, mdp, "patient"):
                menu_patient()

        elif choix == "2":
            ID = input("ID Doctor : ")
            mdp = input("password : ")
            if connect_user(ID, mdp, "doctor"):
                menu_medecin()

        elif choix == "3":
            inscrire_patient()

        elif choix == "4":
            lancer_lia_sante_gemini()

        elif choix == "0":
            print("Bey !")
            break

        else:
            print("invalid choice.")


if __name__ == "__main__":
    main()
