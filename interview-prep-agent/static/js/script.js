// Interview Prep Agent - Frontend JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('roadmapForm');
    const generateBtn = document.getElementById('generateBtn');
    const loadingOverlay = document.getElementById('loadingOverlay');
    const resultsSection = document.getElementById('resultsSection');
    const roadmapContent = document.getElementById('roadmapContent');
    const downloadBtn = document.getElementById('downloadBtn');

    let currentRoadmap = null;

    // Form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();

        const formData = new FormData(form);
        const data = {
            company: formData.get('company'),
            role: formData.get('role'),
            job_description: formData.get('job_description')
        };

        // Show loading
        showLoading();

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                currentRoadmap = result.roadmap;
                displayRoadmap(result.roadmap);
                showResults();
            } else {
                showError(result.error);
            }
        } catch (error) {
            showError('Network error. Please try again.');
        } finally {
            hideLoading();
        }
    });

    // Download functionality
    downloadBtn.addEventListener('click', function() {
        if (currentRoadmap) {
            const dataStr = JSON.stringify(currentRoadmap, null, 2);
            const dataUri = 'data:application/json;charset=utf-8,'+ encodeURIComponent(dataStr);

            const exportFileDefaultName = `roadmap_${currentRoadmap.company.toLowerCase()}_${currentRoadmap.role.toLowerCase().replace(/\s+/g, '_')}.json`;

            const linkElement = document.createElement('a');
            linkElement.setAttribute('href', dataUri);
            linkElement.setAttribute('download', exportFileDefaultName);
            linkElement.click();
        }
    });

    function showLoading() {
        loadingOverlay.style.display = 'flex';
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i><span>Generating...</span>';

        // Animate progress steps
        const steps = document.querySelectorAll('.step');
        steps.forEach((step, index) => {
            setTimeout(() => {
                step.classList.add('active');
            }, index * 1000);
        });
    }

    function hideLoading() {
        loadingOverlay.style.display = 'none';
        generateBtn.disabled = false;
        generateBtn.innerHTML = '<i class="fas fa-magic"></i><span>Generate Roadmap</span>';

        // Reset progress steps
        const steps = document.querySelectorAll('.step');
        steps.forEach(step => step.classList.remove('active'));
    }

    function showResults() {
        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }

    function showError(message) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.innerHTML = `<i class="fas fa-exclamation-triangle"></i> ${message}`;

        // Remove existing error messages
        const existingError = document.querySelector('.error-message');
        if (existingError) {
            existingError.remove();
        }

        // Add new error message
        form.appendChild(errorDiv);

        // Auto-remove after 5 seconds
        setTimeout(() => {
            errorDiv.remove();
        }, 5000);
    }

    function displayRoadmap(roadmap) {
        const html = `
            <div class="roadmap-overview">
                <h3><i class="fas fa-trophy"></i> Interview Preparation Overview</h3>
                <div class="overview-grid">
                    <div class="overview-item">
                        <div class="label">Company</div>
                        <div class="value">${roadmap.company}</div>
                    </div>
                    <div class="overview-item">
                        <div class="label">Role</div>
                        <div class="value">${roadmap.role}</div>
                    </div>
                    <div class="overview-item">
                        <div class="label">Difficulty</div>
                        <div class="value">${getDifficultyBadge(roadmap.difficulty)}</div>
                    </div>
                    <div class="overview-item">
                        <div class="label">Prep Time</div>
                        <div class="value">${roadmap.estimated_prep_time_weeks} weeks</div>
                    </div>
                </div>
            </div>

            <div class="rounds-section">
                <h3><i class="fas fa-list-check"></i> Interview Rounds</h3>
                <div class="rounds-grid">
                    ${roadmap.rounds.map(round => createRoundCard(round)).join('')}
                </div>
            </div>

            <div class="skills-section">
                <h3><i class="fas fa-lightbulb"></i> Key Skills to Focus On</h3>
                <div class="skills-grid">
                    ${roadmap.key_skills.map(skill => `<span class="skill-tag">${skill}</span>`).join('')}
                </div>
            </div>

            <div class="preparation-section">
                <h3><i class="fas fa-route"></i> Recommended Preparation Order</h3>
                <div class="order-list">
                    ${roadmap.recommended_order.map((round, index) =>
                        `<div class="order-item">
                            <span class="order-number">${index + 1}</span>
                            <span class="order-text">${round}</span>
                        </div>`
                    ).join('')}
                </div>
            </div>
        `;

        roadmapContent.innerHTML = html;
    }

    function createRoundCard(round) {
        const roundType = round.type.toLowerCase();
        let iconClass = 'fas fa-code';
        let roundClass = 'round-coding';

        if (roundType.includes('system')) {
            iconClass = 'fas fa-server';
            roundClass = 'round-system';
        } else if (roundType.includes('mcq') || roundType.includes('quiz')) {
            iconClass = 'fas fa-question-circle';
            roundClass = 'round-mcq';
        } else if (roundType.includes('hr') || roundType.includes('behavioral')) {
            iconClass = 'fas fa-users';
            roundClass = 'round-hr';
        }

        return `
            <div class="round-card">
                <div class="round-header">
                    <div class="round-icon ${roundClass}">
                        <i class="${iconClass}"></i>
                    </div>
                    <div>
                        <div class="round-title">${round.type}</div>
                        <div class="round-meta">${round.topics.length} topics to prepare</div>
                    </div>
                </div>
                <div class="topics-list">
                    ${round.topics.map(topic => `<span class="topic-tag">${topic}</span>`).join('')}
                </div>
            </div>
        `;
    }

    function getDifficultyBadge(difficulty) {
        const badges = {
            'Easy': '<span style="color: #10b981; font-weight: 600;">🟢 Easy</span>',
            'Medium': '<span style="color: #f59e0b; font-weight: 600;">🟡 Medium</span>',
            'Hard': '<span style="color: #ef4444; font-weight: 600;">🔴 Hard</span>',
            'Easy-Medium': '<span style="color: #84cc16; font-weight: 600;">🟢 Easy-Medium</span>',
            'Medium-Hard': '<span style="color: #f97316; font-weight: 600;">🟠 Medium-Hard</span>'
        };
        return badges[difficulty] || difficulty;
    }

    // Add some interactive features
    document.querySelectorAll('.topic-tag').forEach(tag => {
        tag.addEventListener('click', function() {
            // Could implement search functionality here
            console.log('Topic clicked:', this.textContent);
        });
    });

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});