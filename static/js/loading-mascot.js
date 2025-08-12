// Dynamic Loading Indicators with Playful Mascot

class LoadingMascot {
    constructor() {
        this.currentTipIndex = 0;
        this.tips = [
            "🎾 Did you know? Dogs can learn over 150 words!",
            "🏃‍♂️ Regular exercise keeps dogs happy and healthy",
            "🧠 Positive reinforcement is the best training method",
            "🐕 Dogs learn faster with consistent routines",
            "❤️ Training strengthens the bond between you and your dog",
            "🎯 Short, frequent sessions work better than long ones",
            "🏆 Every dog can learn with patience and practice",
            "🌟 Socialization is key to a well-behaved dog"
        ];
        this.mascotVariations = [
            'mascot-variation-1',
            'mascot-variation-2', 
            'mascot-variation-3',
            'mascot-variation-4'
        ];
        this.init();
    }

    init() {
        this.createLoadingOverlay();
        this.bindPageTransitions();
        this.bindFormSubmissions();
        this.addPageLoadIndicator();
    }

    createLoadingOverlay() {
        const overlay = document.createElement('div');
        overlay.className = 'loading-overlay';
        overlay.id = 'loading-overlay';
        
        const randomVariation = this.mascotVariations[Math.floor(Math.random() * this.mascotVariations.length)];
        
        overlay.innerHTML = `
            <div class="loading-mascot ${randomVariation}">
                <div class="mascot-dog"></div>
                <div class="loading-text">Training in progress...</div>
                <div class="loading-subtext">Teaching your pup new tricks!</div>
                
                <div class="paw-prints">
                    <span class="paw">🐾</span>
                    <span class="paw">🐾</span>
                    <span class="paw">🐾</span>
                    <span class="paw">🐾</span>
                </div>
                
                <div class="progress-bar">
                    <div class="progress-fill"></div>
                </div>
                
                <div class="loading-tips" id="loading-tips">
                    ${this.tips[0]}
                </div>
            </div>
        `;
        
        document.body.appendChild(overlay);
    }

    show(options = {}) {
        const overlay = document.getElementById('loading-overlay');
        const loadingText = overlay.querySelector('.loading-text');
        const loadingSubtext = overlay.querySelector('.loading-subtext');
        const tipsElement = overlay.querySelector('#loading-tips');
        
        // Customize loading messages
        if (options.text) loadingText.textContent = options.text;
        if (options.subtext) loadingSubtext.textContent = options.subtext;
        
        // Start tip rotation
        this.startTipRotation(tipsElement);
        
        overlay.classList.add('show');
        document.body.style.overflow = 'hidden';
    }

    hide() {
        const overlay = document.getElementById('loading-overlay');
        overlay.classList.remove('show');
        document.body.style.overflow = '';
        this.stopTipRotation();
    }

    startTipRotation(tipsElement) {
        this.tipInterval = setInterval(() => {
            this.currentTipIndex = (this.currentTipIndex + 1) % this.tips.length;
            tipsElement.style.opacity = '0';
            
            setTimeout(() => {
                tipsElement.textContent = this.tips[this.currentTipIndex];
                tipsElement.style.opacity = '1';
            }, 200);
        }, 3000);
    }

    stopTipRotation() {
        if (this.tipInterval) {
            clearInterval(this.tipInterval);
            this.tipInterval = null;
        }
    }

    showMini(element) {
        const miniLoader = document.createElement('span');
        miniLoader.className = 'mini-loading';
        miniLoader.innerHTML = '<span class="mini-paw">🐾</span>';
        element.appendChild(miniLoader);
        return miniLoader;
    }

    hideMini(miniLoader) {
        if (miniLoader && miniLoader.parentNode) {
            miniLoader.parentNode.removeChild(miniLoader);
        }
    }

    addPageLoadIndicator() {
        // Add page transition bar on navigation
        window.addEventListener('beforeunload', () => {
            const transitionBar = document.createElement('div');
            transitionBar.className = 'page-transition';
            document.body.appendChild(transitionBar);
        });
    }

    bindPageTransitions() {
        // Handle navigation links
        document.addEventListener('click', (e) => {
            const link = e.target.closest('a[href]');
            if (link && !link.getAttribute('href').startsWith('#') && 
                !link.getAttribute('href').startsWith('mailto:') &&
                !link.getAttribute('href').startsWith('tel:') &&
                !link.hasAttribute('target')) {
                
                this.show({
                    text: "Fetching your page...",
                    subtext: "Almost there, good dog!"
                });
            }
        });
    }

    bindFormSubmissions() {
        // Handle form submissions
        document.addEventListener('submit', (e) => {
            const form = e.target;
            const submitBtn = form.querySelector('button[type="submit"], input[type="submit"]');
            
            if (submitBtn) {
                submitBtn.classList.add('btn-loading');
                submitBtn.disabled = true;
            }

            // Show appropriate loading message based on form
            let loadingConfig = {
                text: "Processing request...",
                subtext: "Good things take time!"
            };

            if (form.action.includes('book')) {
                loadingConfig = {
                    text: "Booking your session...",
                    subtext: "Setting up training time!"
                };
            } else if (form.action.includes('login')) {
                loadingConfig = {
                    text: "Logging you in...",
                    subtext: "Welcome back, trainer!"
                };
            } else if (form.action.includes('register')) {
                loadingConfig = {
                    text: "Creating your account...",
                    subtext: "Join the pack!"
                };
            } else if (form.action.includes('contact')) {
                loadingConfig = {
                    text: "Sending your message...",
                    subtext: "Woof! Message on its way!"
                };
            }

            this.show(loadingConfig);
        });

        // Handle AJAX form submissions (if any)
        document.addEventListener('ajax:before', () => {
            this.show({
                text: "Loading...",
                subtext: "Fetching fresh data!"
            });
        });

        document.addEventListener('ajax:complete', () => {
            this.hide();
        });
    }

    // Utility method for manual loading states
    static showForAction(action, duration = 2000) {
        const mascot = new LoadingMascot();
        mascot.show({
            text: `${action}...`,
            subtext: "Working on it!"
        });
        
        setTimeout(() => {
            mascot.hide();
        }, duration);
    }

    // Quick loading for button clicks
    static buttonLoading(button, action = "Processing") {
        button.classList.add('btn-loading');
        button.disabled = true;
        
        const originalText = button.textContent;
        button.textContent = action;
        
        return () => {
            button.classList.remove('btn-loading');
            button.disabled = false;
            button.textContent = originalText;
        };
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.loadingMascot = new LoadingMascot();
});

// Auto-hide loading on page load complete
window.addEventListener('load', () => {
    if (window.loadingMascot) {
        setTimeout(() => {
            window.loadingMascot.hide();
        }, 500);
    }
});

// Handle browser back/forward buttons
window.addEventListener('pageshow', (e) => {
    if (e.persisted && window.loadingMascot) {
        window.loadingMascot.hide();
    }
});

// Export for external use
window.LoadingMascot = LoadingMascot;