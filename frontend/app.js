const API_URL = 'http://127.0.0.1:8000/api';

document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const uploadStatus = document.getElementById('upload-status');
    const btnAnalyze = document.getElementById('btn-analyze');
    const jobDescription = document.getElementById('job-description');
    const cvGrid = document.getElementById('cv-grid');
    const loadingOverlay = document.getElementById('loading-overlay');

    // Drag & Drop events
    dropZone.addEventListener('click', () => fileInput.click());

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        handleFiles(e.dataTransfer.files);
    });

    fileInput.addEventListener('change', (e) => {
        handleFiles(e.target.files);
    });

    async function handleFiles(files) {
        for (const file of files) {
            if (file.type !== "application/pdf") {
                addStatusMessage(`${file.name} n'est pas un PDF. Ignoré.`, 'error');
                continue;
            }
            
            const formData = new FormData();
            formData.append('file', file);
            
            try {
                addStatusMessage(`Upload en cours : ${file.name}...`);
                const response = await fetch(`${API_URL}/upload`, {
                    method: 'POST',
                    body: formData
                });
                
                if (response.ok) {
                    addStatusMessage(`${file.name} uploadé avec succès !`, 'success');
                    fetchAndRenderCVs();
                } else {
                    addStatusMessage(`Erreur pour ${file.name}`, 'error');
                }
            } catch (error) {
                console.error("Erreur d'upload", error);
                addStatusMessage(`Erreur réseau pour ${file.name}`, 'error');
            }
        }
    }

    function addStatusMessage(text, type = 'info') {
        const div = document.createElement('div');
        div.className = `uploading-item ${type}`;
        div.textContent = text;
        uploadStatus.appendChild(div);
        setTimeout(() => div.remove(), 4000);
    }

    // Analyse Handler
    btnAnalyze.addEventListener('click', async () => {
        const desc = jobDescription.value.trim();
        if (!desc) {
            alert('Veuillez entrer une description de poste.');
            return;
        }

        loadingOverlay.classList.remove('hidden');

        try {
            const response = await fetch(`${API_URL}/analyze`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ job_description: desc })
            });

            if (response.ok) {
                const results = await response.json();
                renderCVs(results);
            } else {
                alert("L'analyse a échoué.");
            }
        } catch (error) {
            console.error(error);
            alert("Erreur de connexion au serveur.");
        } finally {
            loadingOverlay.classList.add('hidden');
        }
    });

    // Render Logic
    async function fetchAndRenderCVs() {
        try {
            const res = await fetch(`${API_URL}/cvs`);
            const data = await res.json();
            renderCVs(data);
        } catch (e) {
            console.error("Failed to fetch CVs", e);
        }
    }

    function renderCVs(cvs) {
        if (cvs.length === 0) {
            cvGrid.innerHTML = '<p class="empty-state">Aucun CV uploadé.</p>';
            return;
        }

        cvGrid.innerHTML = '';
        cvs.forEach(cv => {
            const borderClass = cv.score >= 70 ? 'high-score' : (cv.score >= 50 ? 'medium-score' : (cv.score !== null ? 'low-score' : ''));
            const scoreClass = cv.score >= 70 ? 'score-high' : (cv.score >= 50 ? 'score-medium' : 'score-low');
            
            const skills = cv.skills_found ? cv.skills_found.split(',').map(s => `<span class="skill-tag">${s.trim()}</span>`).join('') : '';

            const card = document.createElement('div');
            card.className = `cv-card ${borderClass}`;
            card.innerHTML = `
                <div class="cv-header">
                    <div class="cv-title">${cv.filename}</div>
                    <div class="cv-score ${scoreClass}">${cv.score !== null ? cv.score + '%' : '--'}</div>
                </div>
                ${cv.summary ? `<div class="cv-summary">${cv.summary}</div>` : '<div class="cv-summary">En attente d\'analyse</div>'}
                <div class="cv-skills">${skills}</div>
                <div class="feedback-actions">
                    <button class="feedback-btn btn-accept ${cv.feedback === 1 ? 'active' : ''}" onclick="submitFeedback(${cv.id}, 1)">
                        <i class="fa-solid fa-thumbs-up"></i> Pertinent
                    </button>
                    <button class="feedback-btn btn-reject ${cv.feedback === -1 ? 'active' : ''}" onclick="submitFeedback(${cv.id}, -1)">
                        <i class="fa-solid fa-thumbs-down"></i> Rejeté
                    </button>
                </div>
            `;
            cvGrid.appendChild(card);
        });
    }

    // Exposed to global scope for onclick handlers
    window.submitFeedback = async (cvId, feedbackValue) => {
        try {
            await fetch(`${API_URL}/feedback`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ cv_id: cvId, feedback_value: feedbackValue })
            });
            fetchAndRenderCVs(); // reload to show active states
        } catch(e) {
            console.error(e);
        }
    }

    // Initial load
    fetchAndRenderCVs();
});
