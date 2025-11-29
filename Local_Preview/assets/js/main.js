// AI Automation Insiders Academy - Interactive Features

document.addEventListener('DOMContentLoaded', function() {
    // Smooth scrolling for navigation links
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetSection = document.querySelector(targetId);
            if (targetSection) {
                targetSection.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Interactive cards hover effects
    const cards = document.querySelectorAll('.overview-card, .format-card, .phase-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });

    // Progress indicators for timeline items
    const timelineItems = document.querySelectorAll('.timeline-item');
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    timelineItems.forEach(item => {
        item.style.opacity = '0';
        item.style.transform = 'translateY(20px)';
        item.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(item);
    });

    // Dynamic metrics animation
    const metricValues = document.querySelectorAll('.metric-value');
    const animateValue = (element, start, end, duration) => {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            const currentValue = Math.floor(progress * (end - start) + start);
            element.textContent = element.textContent.replace(/\d+/, currentValue);
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    };

    const metricsObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const element = entry.target;
                const text = element.textContent;
                const numbers = text.match(/\d+/g);
                if (numbers) {
                    const endValue = parseInt(numbers[0]);
                    animateValue(element, 0, endValue, 2000);
                    metricsObserver.unobserve(element);
                }
            }
        });
    }, { threshold: 0.5 });

    metricValues.forEach(value => {
        metricsObserver.observe(value);
    });

    // Interactive curriculum timeline
    const weekBlocks = document.querySelectorAll('.week-block');
    weekBlocks.forEach((block, index) => {
        block.addEventListener('click', function() {
            // Toggle expanded state
            const dailyBreakdown = this.querySelector('.daily-breakdown');
            const weekSummary = this.querySelector('.week-summary');
            
            if (dailyBreakdown) {
                const isExpanded = dailyBreakdown.style.display !== 'none';
                dailyBreakdown.style.display = isExpanded ? 'none' : 'grid';
                
                // Add visual indicator
                const title = this.querySelector('h3');
                title.textContent = title.textContent.replace(' ▼', '').replace(' ▶', '');
                title.textContent += isExpanded ? ' ▶' : ' ▼';
            }
        });
    });

    // Content format status updates
    const statusElements = document.querySelectorAll('.status');
    const statusAnimation = () => {
        statusElements.forEach(status => {
            if (status.classList.contains('in-progress')) {
                status.style.opacity = status.style.opacity === '0.5' ? '1' : '0.5';
            }
        });
    };
    
    setInterval(statusAnimation, 1500);

    // Interactive action buttons
    const actionButtons = document.querySelectorAll('.btn');
    actionButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            const buttonText = this.textContent;
            
            if (buttonText.includes('Skool Setup')) {
                // Simulate Skool setup action
                this.style.background = '#10B981';
                this.textContent = '✓ Opening Skool Guide...';
                
                setTimeout(() => {
                    // Open the actual Skool setup guide
                    showSetupModal('skool');
                }, 1000);
                
            } else if (buttonText.includes('Launch Plan')) {
                showSetupModal('launch');
                
            } else if (buttonText.includes('Roadmap')) {
                showSetupModal('roadmap');
            }
        });
    });

    // Modal system for setup guides
    function showSetupModal(type) {
        const modal = document.createElement('div');
        modal.className = 'setup-modal';
        modal.innerHTML = getModalContent(type);
        document.body.appendChild(modal);
        
        // Close modal functionality
        const closeBtn = modal.querySelector('.close-modal');
        closeBtn.addEventListener('click', () => {
            document.body.removeChild(modal);
        });
        
        // Close on outside click
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                document.body.removeChild(modal);
            }
        });
    }

    function getModalContent(type) {
        const content = {
            skool: `
                <div class="modal-content">
                    <h3>🚀 Skool Community Setup</h3>
                    <div class="setup-steps">
                        <div class="step">
                            <h4>Step 1: Create Account</h4>
                            <p>Go to <a href="https://skool.com" target="_blank">Skool.com</a> and create your community account</p>
                        </div>
                        <div class="step">
                            <h4>Step 2: Community Setup</h4>
                            <p>Name: "AI Automation Insiders Academy"<br>
                            URL: butleraiautomation.skool.com</p>
                        </div>
                        <div class="step">
                            <h4>Step 3: Upload Content</h4>
                            <p>Use the content from your AI_Automation_Insiders/Course_Content folder</p>
                        </div>
                        <div class="step">
                            <h4>Step 4: Configure Pricing</h4>
                            <p>Set up $27/month founding member tier</p>
                        </div>
                    </div>
                    <button class="close-modal btn btn-primary">Got It!</button>
                </div>
            `,
            launch: `
                <div class="modal-content">
                    <h3>📅 Launch Plan Overview</h3>
                    <div class="launch-timeline">
                        <div class="phase">
                            <h4>Week 1: Setup & Prep</h4>
                            <ul>
                                <li>Complete Skool community setup</li>
                                <li>Upload Week 1 content</li>
                                <li>Test user journey</li>
                            </ul>
                        </div>
                        <div class="phase">
                            <h4>Week 2: Founding Member Recruitment</h4>
                            <ul>
                                <li>Personal network outreach</li>
                                <li>Social media campaign</li>
                                <li>Discovery calls</li>
                            </ul>
                        </div>
                        <div class="phase">
                            <h4>Week 3-4: Community Launch</h4>
                            <ul>
                                <li>First live sessions</li>
                                <li>Daily engagement</li>
                                <li>Member success stories</li>
                            </ul>
                        </div>
                    </div>
                    <button class="close-modal btn btn-primary">Let's Go!</button>
                </div>
            `,
            roadmap: `
                <div class="modal-content">
                    <h3>🗺️ Complete Roadmap</h3>
                    <div class="roadmap-phases">
                        <div class="roadmap-phase">
                            <h4>Phase 1: Foundation (Month 1)</h4>
                            <p>Community setup, founding members, Week 1-4 curriculum</p>
                            <div class="metrics">Target: 25 members, $675 MRR</div>
                        </div>
                        <div class="roadmap-phase">
                            <h4>Phase 2: Content Expansion (Month 2-3)</h4>
                            <p>Audiobook production, animation creation, advanced modules</p>
                            <div class="metrics">Target: 100 members, $3,500 MRR</div>
                        </div>
                        <div class="roadmap-phase">
                            <h4>Phase 3: Scale & Optimize (Month 4-6)</h4>
                            <p>Marketing campaign, corporate training, team building</p>
                            <div class="metrics">Target: 300 members, $12,000 MRR</div>
                        </div>
                    </div>
                    <button class="close-modal btn btn-primary">I'm Ready!</button>
                </div>
            `
        };
        
        return `
            <div class="modal-overlay">
                ${content[type]}
            </div>
        `;
    }

    // Add progress tracking
    let completedActions = JSON.parse(localStorage.getItem('butlerProgress') || '[]');
    
    function updateProgress(action) {
        if (!completedActions.includes(action)) {
            completedActions.push(action);
            localStorage.setItem('butlerProgress', JSON.stringify(completedActions));
            showProgressNotification(action);
        }
    }
    
    function showProgressNotification(action) {
        const notification = document.createElement('div');
        notification.className = 'progress-notification';
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-check-circle"></i>
                <span>Progress saved: ${action}</span>
            </div>
        `;
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.classList.add('show');
        }, 100);
        
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => {
                if (document.body.contains(notification)) {
                    document.body.removeChild(notification);
                }
            }, 300);
        }, 3000);
    }

    // Content export functionality
    window.exportContent = function(format) {
        const content = {
            overview: document.querySelector('#overview').innerHTML,
            community: document.querySelector('#community').innerHTML,
            curriculum: document.querySelector('#curriculum').innerHTML,
            content: document.querySelector('#content').innerHTML,
            launch: document.querySelector('#launch').innerHTML
        };
        
        if (format === 'json') {
            const blob = new Blob([JSON.stringify(content, null, 2)], 
                { type: 'application/json' });
            downloadFile(blob, 'butler-academy-content.json');
        } else if (format === 'html') {
            const fullHTML = document.documentElement.outerHTML;
            const blob = new Blob([fullHTML], { type: 'text/html' });
            downloadFile(blob, 'butler-academy-preview.html');
        }
    };
    
    function downloadFile(blob, filename) {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);
    }

    // Initialize tooltips for interactive elements
    const tooltipElements = document.querySelectorAll('[data-tooltip]');
    tooltipElements.forEach(element => {
        element.addEventListener('mouseenter', function(e) {
            const tooltip = document.createElement('div');
            tooltip.className = 'tooltip';
            tooltip.textContent = this.dataset.tooltip;
            document.body.appendChild(tooltip);
            
            const rect = this.getBoundingClientRect();
            tooltip.style.left = rect.left + (rect.width / 2) - (tooltip.offsetWidth / 2) + 'px';
            tooltip.style.top = rect.top - tooltip.offsetHeight - 10 + 'px';
            
            this._tooltip = tooltip;
        });
        
        element.addEventListener('mouseleave', function() {
            if (this._tooltip) {
                document.body.removeChild(this._tooltip);
                this._tooltip = null;
            }
        });
    });
});

// Add modal styles
const modalStyles = `
    .setup-modal {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 1000;
    }
    
    .modal-content {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        max-width: 600px;
        max-height: 80vh;
        overflow-y: auto;
        position: relative;
    }
    
    .setup-steps, .launch-timeline, .roadmap-phases {
        margin: 1rem 0;
    }
    
    .step, .phase, .roadmap-phase {
        margin: 1rem 0;
        padding: 1rem;
        background: #F8FAFC;
        border-radius: 8px;
        border-left: 4px solid #2563EB;
    }
    
    .metrics {
        background: #DBEAFE;
        padding: 0.5rem;
        border-radius: 4px;
        margin-top: 0.5rem;
        font-size: 0.9rem;
        color: #1E40AF;
    }
    
    .progress-notification {
        position: fixed;
        top: 20px;
        right: 20px;
        background: #10B981;
        color: white;
        padding: 1rem;
        border-radius: 8px;
        transform: translateX(400px);
        transition: transform 0.3s ease;
        z-index: 1001;
    }
    
    .progress-notification.show {
        transform: translateX(0);
    }
    
    .notification-content {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .tooltip {
        position: absolute;
        background: #1F2937;
        color: white;
        padding: 0.5rem;
        border-radius: 4px;
        font-size: 0.8rem;
        z-index: 1002;
        pointer-events: none;
    }
`;

// Inject modal styles
const styleSheet = document.createElement('style');
styleSheet.textContent = modalStyles;
document.head.appendChild(styleSheet);