// Variables globales
let currentUser = null;
let currentUserType = null;

// Initialisation
document.addEventListener('DOMContentLoaded', function() {
    // Gestionnaires d'événements
    document.getElementById('loginForm').addEventListener('submit', handleLogin);
    document.getElementById('registerForm').addEventListener('submit', handleRegister);
    
    // Initialiser les fichiers JSON s'ils n'existent pas
    initializeDataFiles();
});

// Gestion des onglets de connexion
function switchTab(userType) {
    const tabs = document.querySelectorAll('.tab-btn');
    tabs.forEach(tab => tab.classList.remove('active'));
    event.target.classList.add('active');
    currentUserType = userType;
}

// Navigation entre les pages
function showLoginPage() {
    hideAllPages();
    document.getElementById('loginPage').classList.add('active');
    // Réinitialiser le formulaire
    document.getElementById('loginForm').reset();
}

function showRegisterPage() {
    hideAllPages();
    document.getElementById('registerPage').classList.add('active');
    // Réinitialiser le formulaire
    document.getElementById('registerForm').reset();
}

function showPatientDashboard() {
    hideAllPages();
    document.getElementById('patientDashboard').classList.add('active');
    showPatientSection('info');
}

function showDoctorDashboard() {
    hideAllPages();
    document.getElementById('doctorDashboard').classList.add('active');
    showDoctorSection('consultations');
}

function hideAllPages() {
    const pages = document.querySelectorAll('.page');
    pages.forEach(page => page.classList.remove('active'));
}

// Gestion de la connexion
async function handleLogin(event) {
    event.preventDefault();
    
    const userId = document.getElementById('userId').value.trim();
    const password = document.getElementById('password').value;
    const userType = currentUserType || 'patient';
    
    if (!userId || !password) {
        showNotification('Veuillez remplir tous les champs', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/health/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                id: userId,
                password: password,
                user_type: userType
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentUser = userId;
            currentUserType = userType;
            showNotification('Connexion réussie!', 'success');
            
            if (userType === 'patient') {
                showPatientDashboard();
            } else {
                showDoctorDashboard();
            }
        } else {
            showNotification(data.message || 'Identifiants incorrects', 'error');
        }
    } catch (error) {
        console.error('Erreur de connexion:', error);
        showNotification('Erreur de connexion au serveur', 'error');
    }
}

// Gestion de l'inscription
async function handleRegister(event) {
    event.preventDefault();
    
    // Validation des champs obligatoires
    const requiredFields = [
        'lastName', 'firstName', 'gender', 'birthDate', 
        'birthPlace', 'bloodGroup', 'emergencyContact', 'regPassword'
    ];
    
    for (const field of requiredFields) {
        const element = document.getElementById(field);
        if (!element.value.trim()) {
            showNotification(`Le champ "${element.previousElementSibling.textContent}" est obligatoire`, 'error');
            element.focus();
            return;
        }
    }
    
    const formData = {
        last_name: document.getElementById('lastName').value.trim(),
        first_name: document.getElementById('firstName').value.trim(),
        gender: document.getElementById('gender').value,
        date_of_birth: formatDateForAPI(document.getElementById('birthDate').value),
        place_of_birth: document.getElementById('birthPlace').value.trim(),
        blood_group: document.getElementById('bloodGroup').value,
        medical_history: document.getElementById('medicalHistory').value.trim() || 'Aucun',
        known_allergies: document.getElementById('allergies').value.trim() || 'Aucune',
        emergency_contact: document.getElementById('emergencyContact').value.trim(),
        password: document.getElementById('regPassword').value
    };
    
    // Validation de la date de naissance
    if (!isValidDate(formData.date_of_birth)) {
        showNotification('Date de naissance invalide', 'error');
        return;
    }
    
    // Validation du mot de passe
    if (!validatePassword(formData.password)) {
        showNotification('Le mot de passe doit contenir au moins 8 caractères, 1 majuscule et 1 chiffre', 'error');
        return;
    }
    
    try {
        console.log('Envoi des données d\'inscription:', formData);
        
        const response = await fetch('/api/health/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        console.log('Réponse du serveur:', data);
        
        if (data.success) {
            showNotification(`Inscription réussie! Votre ID patient est: ${data.patient_id || data.user_id}`, 'success');
            setTimeout(() => {
                showLoginPage();
            }, 3000);
        } else {
            showNotification(data.message || 'Erreur lors de l\'inscription', 'error');
        }
    } catch (error) {
        console.error('Erreur d\'inscription:', error);
        showNotification('Erreur de connexion au serveur', 'error');
    }
}

// Déconnexion
async function logout() {
    try {
        await fetch('/api/health/logout', {
            method: 'POST'
        });
    } catch (error) {
        console.error('Erreur lors de la déconnexion:', error);
    } finally {
        currentUser = null;
        currentUserType = null;
        showNotification('Déconnexion réussie', 'info');
        showLoginPage();
    }
}

// Sections du dashboard patient
function showPatientSection(section) {
    // Mettre à jour le menu actif
    const menuItems = document.querySelectorAll('#patientDashboard .menu-item');
    menuItems.forEach(item => item.classList.remove('active'));
    event.target.classList.add('active');
    
    const content = document.getElementById('patientContent');
    
    switch(section) {
        case 'info':
            loadPatientInfo(content);
            break;
        case 'appointments':
            loadPatientAppointments(content);
            break;
        case 'vaccines':
            loadPatientVaccines(content);
            break;
        case 'exams':
            loadPatientExams(content);
            break;
        case 'consultations':
            loadPatientConsultations(content);
            break;
        case 'ai':
            loadAIChat(content);
            break;
    }
}

// Sections du dashboard médecin
function showDoctorSection(section) {
    // Mettre à jour le menu actif
    const menuItems = document.querySelectorAll('#doctorDashboard .menu-item');
    menuItems.forEach(item => item.classList.remove('active'));
    event.target.classList.add('active');
    
    const content = document.getElementById('doctorContent');
    
    switch(section) {
        case 'consultations':
            loadDoctorConsultations(content);
            break;
        case 'newConsultation':
            loadNewConsultationForm(content);
            break;
        case 'prescribeExam':
            loadPrescribeExamForm(content);
            break;
        case 'addVaccine':
            loadAddVaccineForm(content);
            break;
        case 'scheduleAppointment':
            loadScheduleAppointmentForm(content);
            break;
    }
}

// Chargement des informations patient
async function loadPatientInfo(container) {
    try {
        container.innerHTML = '<div class="card"><p>Chargement...</p></div>';
        
        const response = await fetch('/api/health/patient/info');
        const data = await response.json();
        
        if (data.success) {
            container.innerHTML = `
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-user"></i>
                        <h3>Mes informations personnelles</h3>
                    </div>
                    <div class="info-grid">
                        <div class="info-item">
                            <strong>Nom:</strong> ${data.data.last_name || 'Non renseigné'}
                        </div>
                        <div class="info-item">
                            <strong>Prénom:</strong> ${data.data.first_name || 'Non renseigné'}
                        </div>
                        <div class="info-item">
                            <strong>Sexe:</strong> ${data.data.gender || 'Non renseigné'}
                        </div>
                        <div class="info-item">
                            <strong>Date de naissance:</strong> ${formatDateForDisplay(data.data.date_of_birth) || 'Non renseigné'}
                        </div>
                        <div class="info-item">
                            <strong>Lieu de naissance:</strong> ${data.data.place_of_birth || 'Non renseigné'}
                        </div>
                        <div class="info-item">
                            <strong>Groupe sanguin:</strong> ${data.data.blood_group || 'Non renseigné'}
                        </div>
                        <div class="info-item">
                            <strong>Antécédents médicaux:</strong> ${data.data.medical_history || 'Aucun'}
                        </div>
                        <div class="info-item">
                            <strong>Allergies:</strong> ${data.data.known_allergies || 'Aucune'}
                        </div>
                        <div class="info-item">
                            <strong>Contact d'urgence:</strong> ${data.data.emergency_contact || 'Non renseigné'}
                        </div>
                    </div>
                </div>
            `;
        } else {
            container.innerHTML = '<div class="card"><p>Erreur lors du chargement des informations</p></div>';
        }
    } catch (error) {
        console.error('Erreur:', error);
        container.innerHTML = '<div class="card"><p>Erreur de connexion au serveur</p></div>';
    }
}

// Chargement des rendez-vous patient
async function loadPatientAppointments(container) {
    try {
        container.innerHTML = '<div class="card"><p>Chargement...</p></div>';
        
        const response = await fetch('/api/health/patient/appointments');
        const data = await response.json();
        
        if (data.success) {
            let tableContent = '';
            if (data.data && data.data.length > 0) {
                tableContent = `
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Médecin</th>
                                <th>Date</th>
                                <th>Commentaire</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${data.data.map(appointment => `
                                <tr>
                                    <td>${appointment.doctor_name || 'Médecin'}</td>
                                    <td>${formatDateForDisplay(appointment.date) || appointment.date}</td>
                                    <td>${appointment.comment || '-'}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                `;
            } else {
                tableContent = '<p>Aucun rendez-vous trouvé.</p>';
            }
            
            container.innerHTML = `
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-calendar-alt"></i>
                        <h3>Mes rendez-vous</h3>
                    </div>
                    ${tableContent}
                </div>
            `;
        }
    } catch (error) {
        console.error('Erreur:', error);
        container.innerHTML = '<div class="card"><p>Erreur de connexion</p></div>';
    }
}

// Chargement des vaccins patient
async function loadPatientVaccines(container) {
    try {
        container.innerHTML = '<div class="card"><p>Chargement...</p></div>';
        
        const response = await fetch('/api/health/patient/vaccines');
        const data = await response.json();
        
        if (data.success) {
            let tableContent = '';
            if (data.data && data.data.length > 0) {
                tableContent = `
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Vaccin</th>
                                <th>Date</th>
                                <th>Commentaire</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${data.data.map(vaccine => `
                                <tr>
                                    <td>${vaccine.name || 'Vaccin'}</td>
                                    <td>${formatDateForDisplay(vaccine.date) || vaccine.date}</td>
                                    <td>${vaccine.comment || '-'}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                `;
            } else {
                tableContent = '<p>Aucun vaccin trouvé.</p>';
            }
            
            container.innerHTML = `
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-syringe"></i>
                        <h3>Mes vaccins</h3>
                    </div>
                    ${tableContent}
                </div>
            `;
        }
    } catch (error) {
        console.error('Erreur:', error);
        container.innerHTML = '<div class="card"><p>Erreur de connexion</p></div>';
    }
}

// Chargement des examens patient
async function loadPatientExams(container) {
    try {
        container.innerHTML = '<div class="card"><p>Chargement...</p></div>';
        
        const response = await fetch('/api/health/patient/exams');
        const data = await response.json();
        
        if (data.success) {
            let tableContent = '';
            if (data.data && data.data.length > 0) {
                tableContent = `
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Type d'examen</th>
                                <th>Date</th>
                                <th>Commentaire</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${data.data.map(exam => `
                                <tr>
                                    <td>${exam.type || 'Examen'}</td>
                                    <td>${formatDateForDisplay(exam.date) || exam.date}</td>
                                    <td>${exam.comment || '-'}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                `;
            } else {
                tableContent = '<p>Aucun examen trouvé.</p>';
            }
            
            container.innerHTML = `
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-microscope"></i>
                        <h3>Mes examens</h3>
                    </div>
                    ${tableContent}
                </div>
            `;
        }
    } catch (error) {
        console.error('Erreur:', error);
        container.innerHTML = '<div class="card"><p>Erreur de connexion</p></div>';
    }
}

// Chargement des consultations patient
async function loadPatientConsultations(container) {
    try {
        container.innerHTML = '<div class="card"><p>Chargement...</p></div>';
        
        const response = await fetch('/api/health/patient/consultations');
        const data = await response.json();
        
        if (data.success) {
            let tableContent = '';
            if (data.data && data.data.length > 0) {
                tableContent = `
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Médecin</th>
                                <th>Date</th>
                                <th>Diagnostic</th>
                                <th>Médicaments</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${data.data.map(consultation => `
                                <tr>
                                    <td>${consultation.doctor_name || consultation.id_Doctor || 'Médecin'}</td>
                                    <td>${formatDateForDisplay(consultation.date) || consultation.date}</td>
                                    <td>${consultation.Diagnosis || consultation.diagnosis || '-'}</td>
                                    <td>${Array.isArray(consultation.medications) ? consultation.medications.join(', ') : (consultation.medications || '-')}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                `;
            } else {
                tableContent = '<p>Aucune consultation trouvée.</p>';
            }
            
            container.innerHTML = `
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-notes-medical"></i>
                        <h3>Mes consultations</h3>
                    </div>
                    ${tableContent}
                </div>
            `;
        }
    } catch (error) {
        console.error('Erreur:', error);
        container.innerHTML = '<div class="card"><p>Erreur de connexion</p></div>';
    }
}

// Chat IA
function loadAIChat(container) {
    container.innerHTML = `
        <div class="card">
            <div class="card-header">
                <i class="fas fa-robot"></i>
                <h3>Assistant IA Santé</h3>
            </div>
            <div class="chat-container">
                <div class="chat-messages" id="chatMessages">
                    <div class="chat-message ai">
                        Bonjour! Je suis votre assistant santé. Comment puis-je vous aider aujourd'hui?
                    </div>
                </div>
                <div class="chat-input">
                    <input type="text" id="chatInput" placeholder="Tapez votre message...">
                    <button onclick="sendMessage()">
                        <i class="fas fa-paper-plane"></i>
                    </button>
                </div>
            </div>
        </div>
    `;
    
    // Gestionnaire pour la touche Entrée
    document.getElementById('chatInput').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
}

async function sendMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    const messagesContainer = document.getElementById('chatMessages');
    
    // Ajouter le message de l'utilisateur
    messagesContainer.innerHTML += `
        <div class="chat-message user">${message}</div>
    `;
    
    input.value = '';
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    
    try {
        const response = await fetch('/api/health/ai/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        const data = await response.json();
        
        if (data.success) {
            messagesContainer.innerHTML += `
                <div class="chat-message ai">${data.response}</div>
            `;
        } else {
            messagesContainer.innerHTML += `
                <div class="chat-message ai">Désolé, je ne peux pas répondre pour le moment.</div>
            `;
        }
    } catch (error) {
        messagesContainer.innerHTML += `
            <div class="chat-message ai">Erreur de connexion.</div>
        `;
    }
    
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Fonctions pour le médecin
async function loadDoctorConsultations(container) {
    try {
        container.innerHTML = '<div class="card"><p>Chargement...</p></div>';
        
        const response = await fetch('/api/health/doctor/consultations');
        const data = await response.json();
        
        if (data.success) {
            let tableContent = '';
            if (data.data && data.data.length > 0) {
                tableContent = `
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Patient</th>
                                <th>Date</th>
                                <th>Diagnostic</th>
                                <th>Médicaments</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${data.data.map(consultation => `
                                <tr>
                                    <td>${consultation.patient_name || consultation.id_patient || 'Patient'}</td>
                                    <td>${formatDateForDisplay(consultation.date) || consultation.date}</td>
                                    <td>${consultation.Diagnosis || consultation.diagnosis || '-'}</td>
                                    <td>${Array.isArray(consultation.medications) ? consultation.medications.join(', ') : (consultation.medications || '-')}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                `;
            } else {
                tableContent = '<p>Aucune consultation trouvée.</p>';
            }
            
            container.innerHTML = `
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-notes-medical"></i>
                        <h3>Mes consultations</h3>
                    </div>
                    ${tableContent}
                </div>
            `;
        }
    } catch (error) {
        console.error('Erreur:', error);
        container.innerHTML = '<div class="card"><p>Erreur de connexion</p></div>';
    }
}

function loadNewConsultationForm(container) {
    container.innerHTML = `
        <div class="card">
            <div class="card-header">
                <i class="fas fa-plus-circle"></i>
                <h3>Nouvelle consultation</h3>
            </div>
            <form id="consultationForm">
                <div class="form-group">
                    <label for="patientId">ID Patient</label>
                    <input type="text" id="patientId" required>
                </div>
                <div class="form-group">
                    <label for="diagnosis">Diagnostic</label>
                    <textarea id="diagnosis" rows="3" required></textarea>
                </div>
                <div class="form-group">
                    <label for="medications">Médicaments (séparés par des virgules)</label>
                    <input type="text" id="medications">
                </div>
                <button type="submit" class="btn-primary">
                    <i class="fas fa-save"></i>
                    Enregistrer la consultation
                </button>
            </form>
        </div>
    `;
    
    document.getElementById('consultationForm').addEventListener('submit', handleNewConsultation);
}

async function handleNewConsultation(event) {
    event.preventDefault();
    
    const formData = {
        patient_id: document.getElementById('patientId').value.trim(),
        diagnosis: document.getElementById('diagnosis').value.trim(),
        medications: document.getElementById('medications').value.split(',').map(m => m.trim()).filter(m => m)
    };
    
    if (!formData.patient_id || !formData.diagnosis) {
        showNotification('Veuillez remplir tous les champs obligatoires', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/health/doctor/add_consultation', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Consultation ajoutée avec succès', 'success');
            document.getElementById('consultationForm').reset();
        } else {
            showNotification(data.message || 'Erreur lors de l\'ajout de la consultation', 'error');
        }
    } catch (error) {
        console.error('Erreur:', error);
        showNotification('Erreur lors de l\'ajout de la consultation', 'error');
    }
}

// Fonctions utilitaires
function formatDateForAPI(dateString) {
    if (!dateString) return '';
    const date = new Date(dateString);
    if (isNaN(date.getTime())) return '';
    
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
}

function formatDateForDisplay(dateString) {
    if (!dateString) return '';
    const date = new Date(dateString);
    if (isNaN(date.getTime())) return dateString;
    
    return date.toLocaleDateString('fr-FR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric'
    });
}

function isValidDate(dateString) {
    const date = new Date(dateString);
    return !isNaN(date.getTime());
}

function validatePassword(password) {
    return password.length >= 8 && 
           /[A-Z]/.test(password) && 
           /\d/.test(password);
}

function showNotification(message, type) {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = `notification ${type}`;
    notification.classList.add('show');
    
    setTimeout(() => {
        notification.classList.remove('show');
    }, 5000);
}

async function initializeDataFiles() {
    // Cette fonction pourrait initialiser les fichiers JSON côté serveur si nécessaire
    try {
        await fetch('/api/health/initialize', { method: 'POST' });
    } catch (error) {
        console.log('Initialisation des fichiers:', error);
    }
}

// Fonctions manquantes pour le médecin
function loadPrescribeExamForm(container) {
    container.innerHTML = `
        <div class="card">
            <div class="card-header">
                <i class="fas fa-microscope"></i>
                <h3>Prescrire un examen</h3>
            </div>
            <p>Fonctionnalité en cours de développement...</p>
        </div>
    `;
}

function loadAddVaccineForm(container) {
    container.innerHTML = `
        <div class="card">
            <div class="card-header">
                <i class="fas fa-syringe"></i>
                <h3>Ajouter un vaccin</h3>
            </div>
            <p>Fonctionnalité en cours de développement...</p>
        </div>
    `;
}

function loadScheduleAppointmentForm(container) {
    container.innerHTML = `
        <div class="card">
            <div class="card-header">
                <i class="fas fa-calendar-plus"></i>
                <h3>Programmer un rendez-vous</h3>
            </div>
            <p>Fonctionnalité en cours de développement...</p>
        </div>
    `;
}