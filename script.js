// Plant Disease Detection System - Professional JavaScript

class PlantDiseaseDetector {
    constructor() {
        this.init();
    }

    init() {
        // Initialize all components
        this.initElements();
        this.initDiseaseDatabase();
        this.initEventListeners();
        this.initGallery();
        this.initToastSystem();
        
        console.log('Plant Disease Detector initialized');
    }

    initElements() {
        // DOM Elements
        this.elements = {
            // Upload Section
            uploadArea: document.querySelector('.upload-area'),
            fileInput: document.querySelector('.file-input'),
            fileInfo: document.querySelector('.file-info'),
            previewContainer: document.querySelector('.preview-container'),
            imagePreview: document.getElementById('imagePreview'),
            analyzeBtn: document.getElementById('analyzeBtn'),
            cameraBtn: document.getElementById('cameraBtn'),
            
            // Results Section
            resultsSection: document.getElementById('resultsSection'),
            diseaseName: document.getElementById('diseaseName'),
            diseaseDescription: document.getElementById('diseaseDescription'),
            confidenceFill: document.getElementById('confidenceFill'),
            confidenceText: document.getElementById('confidenceText'),
            diseaseDetails: document.getElementById('diseaseDetails'),
            treatmentGrid: document.getElementById('treatmentGrid'),
            preventiveMeasures: document.getElementById('preventiveMeasures'),
            referenceImages: document.getElementById('referenceImages'),
            
            // Gallery
            diseaseGallery: document.getElementById('diseaseGallery'),
            
            // Modals
            faqModal: document.getElementById('faqModal')
        };

        this.state = {
            currentFile: null,
            isProcessing: false,
            toastId: 0
        };
    }

    initDiseaseDatabase() {
        // Comprehensive disease database with high-quality images
        this.diseases = {
            "tomato_early_blight": {
                name: "Tomato Early Blight",
                description: "Fungal disease causing dark spots with target-like rings",
                confidence: 94,
                symptoms: [
                    "Dark brown spots with concentric rings",
                    "Yellowing of lower leaves first",
                    "Leaf curling and drying",
                    "Lesions on stems and fruits"
                ],
                causes: [
                    "Alternaria solani fungus",
                    "Warm, humid weather conditions",
                    "Poor air circulation in field",
                    "Infected plant debris in soil"
                ],
                organicTreatment: [
                    "Apply neem oil spray every 7-10 days",
                    "Use baking soda solution (1 tbsp per gallon of water)",
                    "Apply garlic or chili spray as natural fungicide",
                    "Remove and burn infected leaves immediately"
                ],
                chemicalTreatment: [
                    "Chlorothalonil - Apply at first sign, repeat every 7-10 days",
                    "Mancozeb - Effective preventive fungicide",
                    "Copper-based fungicides for early stage control"
                ],
                prevention: [
                    "Practice 3-year crop rotation",
                    "Use disease-resistant tomato varieties",
                    "Space plants 24-36 inches apart",
                    "Water at base, avoid overhead irrigation",
                    "Remove plant debris after harvest"
                ],
                riskLevel: "Medium",
                affectedCrops: ["Tomato", "Potato", "Eggplant"],
                referenceImages: [
                    "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                    "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
                ]
            },
            
            "powdery_mildew": {
                name: "Powdery Mildew",
                description: "White powdery fungal growth on leaf surfaces",
                confidence: 88,
                symptoms: [
                    "White powdery spots on upper leaf surfaces",
                    "Leaf curling and distortion",
                    "Stunted plant growth",
                    "Premature leaf drop in severe cases"
                ],
                causes: [
                    "Various fungal species (Erysiphales)",
                    "High humidity with moderate temperatures",
                    "Poor air circulation around plants",
                    "Overcrowding of plants"
                ],
                organicTreatment: [
                    "Milk spray (1 part milk to 9 parts water)",
                    "Baking soda solution with soap",
                    "Neem oil application every 7 days",
                    "Sulfur dust application on affected areas"
                ],
                chemicalTreatment: [
                    "Myclobutanil - Systemic fungicide",
                    "Propiconazole - Broad-spectrum control",
                    "Triadimefon - Early stage application"
                ],
                prevention: [
                    "Plant in full sunlight areas",
                    "Ensure proper spacing between plants",
                    "Avoid overhead watering methods",
                    "Use resistant plant varieties",
                    "Prune for better air circulation"
                ],
                riskLevel: "Low",
                affectedCrops: ["Cucumber", "Squash", "Melons", "Grapes"],
                referenceImages: [
                    "https://images.unsplash.com/photo-1518837695005-2083093ee35b?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                    "https://images.unsplash.com/photo-1551754655-cd27e38d2076?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
                ]
            },
            
            "late_blight": {
                name: "Late Blight",
                description: "Destructive disease affecting potatoes and tomatoes",
                confidence: 96,
                symptoms: [
                    "Water-soaked lesions on leaves",
                    "White fungal growth on undersides",
                    "Rapid plant collapse in wet conditions",
                    "Brown lesions on stems and fruits"
                ],
                causes: [
                    "Phytophthora infestans pathogen",
                    "Cool, wet weather conditions",
                    "High relative humidity (>90%)",
                    "Infected seed potatoes or transplants"
                ],
                organicTreatment: [
                    "Copper-based fungicides as preventive measure",
                    "Remove and destroy infected plants immediately",
                    "Apply bio-fungicides containing Bacillus subtilis",
                    "Improve field drainage to reduce moisture"
                ],
                chemicalTreatment: [
                    "Chlorothalonil - Apply before infection spreads",
                    "Metalaxyl-based systemic fungicides",
                    "Famoxadone + Cymoxanil combination products"
                ],
                prevention: [
                    "Use certified disease-free seeds only",
                    "Practice 3-4 year crop rotation",
                    "Ensure good field drainage system",
                    "Avoid working in fields when wet",
                    "Destroy volunteer plants between seasons"
                ],
                riskLevel: "High",
                affectedCrops: ["Potato", "Tomato"],
                referenceImages: [
                    "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                    "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
                ]
            },
            
            "healthy_plant": {
                name: "Healthy Plant",
                description: "No disease detected - Plant is in good health",
                confidence: 98,
                symptoms: ["Vibrant green leaves", "Strong stem growth", "Normal flowering and fruiting"],
                maintenance: [
                    "Continue regular watering schedule",
                    "Apply balanced fertilizer every 4 weeks",
                    "Monitor for pests regularly",
                    "Prune dead or damaged branches"
                ],
                prevention: [
                    "Maintain proper plant spacing",
                    "Ensure 6-8 hours of sunlight daily",
                    "Test soil pH annually",
                    "Practice crop rotation planning"
                ],
                riskLevel: "None",
                referenceImages: [
                    "https://images.unsplash.com/photo-1591132811703-2dcd5950d2c9?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                    "https://images.unsplash.com/photo-1500382017468-9049fed747ef?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
                ]
            }
        };

        // Common diseases for gallery
        this.commonDiseases = [
            {
                id: "tomato_early_blight",
                name: "Tomato Early Blight",
                image: "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                crops: ["Tomato", "Potato", "Eggplant"],
                description: "Fungal disease with concentric rings"
            },
            {
                id: "powdery_mildew",
                name: "Powdery Mildew",
                image: "https://images.unsplash.com/photo-1518837695005-2083093ee35b?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                crops: ["Cucumber", "Squash", "Grapes", "Roses"],
                description: "White powdery fungal growth"
            },
            {
                id: "late_blight",
                name: "Late Blight",
                image: "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                crops: ["Potato", "Tomato"],
                description: "Water-soaked lesions, rapid spread"
            },
            {
                id: "rust_disease",
                name: "Plant Rust",
                image: "https://images.unsplash.com/photo-1551754655-cd27e38d2076?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80",
                crops: ["Bean", "Wheat", "Corn"],
                description: "Rust-colored pustules on leaves"
            }
        ];
    }

    initEventListeners() {
        // Upload area interactions
        if(this.elements.uploadArea) {
            this.elements.uploadArea.addEventListener('click', () => this.triggerFileInput());
            this.elements.uploadArea.addEventListener('dragover', (e) => this.handleDragOver(e));
            this.elements.uploadArea.addEventListener('dragleave', () => this.handleDragLeave());
            this.elements.uploadArea.addEventListener('drop', (e) => this.handleDrop(e));
        }
        
        // File input
        if(this.elements.fileInput) {
            this.elements.fileInput.addEventListener('change', (e) => this.handleFileSelect(e));
        }
        
        // Buttons
        if(this.elements.analyzeBtn) {
            this.elements.analyzeBtn.addEventListener('click', () => this.analyzeImage());
        }
        if(this.elements.cameraBtn) {
            this.elements.cameraBtn.addEventListener('click', () => this.useCamera());
        }
        
        // Close modal on outside click
        document.addEventListener('click', (e) => {
            if (e.target === this.elements.faqModal) {
                this.hideModal();
            }
        });
        
        // Initialize scroll animations
        this.initScrollAnimations();
    }

    initGallery() {
        const gallery = this.elements.diseaseGallery;
        if (!gallery) return;
        
        gallery.innerHTML = this.commonDiseases.map(disease => `
            <div class="disease-card" onclick="detector.showDiseaseDetails('${disease.id}')">
                <div class="disease-image">
                    <img src="${disease.image}" alt="${disease.name}" loading="lazy">
                </div>
                <div class="disease-info">
                    <h4>${disease.name}</h4>
                    <p><i class="fas fa-seedling"></i> ${disease.crops.join(', ')}</p>
                    <p style="font-size: 0.9rem; color: #666; margin-top: 0.5rem;">
                        ${disease.description}
                    </p>
                    <button class="btn" style="margin-top: 1rem; padding: 0.5rem 1rem; background: var(--light-green); color: var(--primary-green);">
                        View Details <i class="fas fa-arrow-right"></i>
                    </button>
                </div>
            </div>
        `).join('');
    }

    initToastSystem() {
        // Create toast container
        this.toastContainer = document.createElement('div');
        this.toastContainer.className = 'toast-container';
        // Add CSS for toast
        const style = document.createElement('style');
        style.innerHTML = `
            .toast-container { position: fixed; top: 20px; right: 20px; z-index: 9999; }
            .toast { 
                background: white; padding: 1rem; margin-bottom: 10px; border-radius: 8px; 
                box-shadow: 0 4px 12px rgba(0,0,0,0.15); display: flex; align-items: center; gap: 10px;
                transform: translateX(100%); transition: transform 0.3s ease; min-width: 300px;
            }
            .toast.show { transform: translateX(0); }
            .toast.success { border-left: 4px solid var(--accent-green); }
            .toast.error { border-left: 4px solid var(--warning-red); }
            .toast.info { border-left: 4px solid var(--info-blue); }
        `;
        document.head.appendChild(style);
        document.body.appendChild(this.toastContainer);
    }

    initScrollAnimations() {
        // Add scroll animation to elements
        const animateOnScroll = () => {
            const elements = document.querySelectorAll('.disease-card, .treatment-card, .stat');
            
            elements.forEach(element => {
                const elementTop = element.getBoundingClientRect().top;
                const elementVisible = 150;
                
                if (elementTop < window.innerHeight - elementVisible) {
                    element.style.opacity = "1";
                    element.style.transform = "translateY(0)";
                }
            });
        };
        
        // Set initial styles
        document.querySelectorAll('.disease-card, .treatment-card, .stat').forEach(el => {
            el.style.opacity = "0";
            el.style.transform = "translateY(20px)";
            el.style.transition = "all 0.5s ease";
        });
        
        window.addEventListener('scroll', animateOnScroll);
        // Trigger once on load
        setTimeout(animateOnScroll, 100);
    }

    triggerFileInput() {
        this.elements.fileInput.click();
    }

    handleDragOver(e) {
        e.preventDefault();
        this.elements.uploadArea.classList.add('active');
        this.elements.uploadArea.style.borderColor = 'var(--accent-green)';
        this.elements.uploadArea.style.background = '#f1f8e9';
    }

    handleDragLeave() {
        this.elements.uploadArea.classList.remove('active');
        this.elements.uploadArea.style.borderColor = '#c8e6c9';
        this.elements.uploadArea.style.background = '#f9fdf8';
    }

    handleDrop(e) {
        e.preventDefault();
        this.handleDragLeave();
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            this.handleFile(files[0]);
        }
    }

    handleFileSelect(e) {
        const file = e.target.files[0];
        if (file) {
            this.handleFile(file);
        }
    }

    handleFile(file) {
        // Validate file
        if (!file.type.startsWith('image/')) {
            this.showToast('Please select an image file (JPG, PNG)', 'error');
            return;
        }

        if (file.size > 5 * 1024 * 1024) {
            this.showToast('File size must be less than 5MB', 'error');
            return;
        }

        this.state.currentFile = file;

        // Update file info with animation
        this.elements.fileInfo.innerHTML = `
            <div style="display: flex; align-items: center; gap: 0.5rem; justify-content: center;">
                <i class="fas fa-check-circle" style="color: var(--accent-green);"></i>
                <span>${file.name} (${(file.size / 1024).toFixed(0)} KB)</span>
            </div>
            <small style="color: #666;">Ready for analysis</small>
        `;
        
        // Add success animation
        this.elements.fileInfo.style.animation = 'fadeIn 0.5s ease';

        // Show preview
        const reader = new FileReader();
        reader.onload = (e) => {
            this.elements.imagePreview.src = e.target.result;
            this.elements.previewContainer.style.display = 'block';
            
            // Animate preview appearance
            setTimeout(() => {
                this.elements.previewContainer.style.opacity = '1';
                this.elements.previewContainer.style.transform = 'translateY(0)';
            }, 10);
        };
        reader.readAsDataURL(file);

        this.showToast('Image uploaded successfully', 'success');
    }

    async analyzeImage() {
        if (!this.state.currentFile) {
            this.showToast('Please select an image first', 'error');
            return;
        }

        if (this.state.isProcessing) {
            return;
        }

        this.state.isProcessing = true;
        
        // Show loading state
        this.elements.analyzeBtn.innerHTML = '<i class="fas fa-cog fa-spin"></i> Analyzing...';
        this.elements.analyzeBtn.disabled = true;
        
        // Show processing message
        this.elements.fileInfo.innerHTML = `
            <div style="display: flex; align-items: center; gap: 0.5rem; justify-content: center;">
                <div class="spinner" style="width: 20px; height: 20px;"></div>
                <span>Analying with Cloud AI...</span>
            </div>
        `;

        try {
            const formData = new FormData();
            formData.append('image', this.state.currentFile);

            const response = await fetch('https://cf5ed647f30def.lhr.life/api/detections/analyze', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errText = await response.text();
                throw new Error(`Server error: ${response.status} - ${errText}`);
            }

            const data = await response.json();
             
             // Map API response to frontend format
             const diseaseForDisplay = {
                name: data.disease.name,
                description: data.disease.description,
                confidence: Math.round(data.confidence),
                symptoms: data.disease.symptoms,
                organicTreatment: data.treatments.organic,
                chemicalTreatment: data.treatments.chemical,
                prevention: data.prevention,
                riskLevel: data.disease.risk_level,
                affectedCrops: data.disease.affected_crops,
                referenceImages: data.reference_images || []
            };

            // Display results
            this.displayResults(diseaseForDisplay);
            this.showToast('Analysis complete! Check results below.', 'success');

        } catch (error) {
            console.error('Analysis failed:', error);
            let errorMessage = error.message;
            if (error instanceof TypeError && errorMessage.includes('fetch')) {
                errorMessage = "Failed to fetch data from server. Please ensure the backend server is running (Run START.bat).";
            }
            this.showToast('Analysis failed: ' + errorMessage, 'error');
            this.elements.fileInfo.innerHTML = `<span style="color: var(--warning-red)">Error: ${errorMessage}</span>`;
        } finally {
            // Reset button state
            this.elements.analyzeBtn.innerHTML = '<i class="fas fa-search"></i> Analyze with Edge AI';
            this.elements.analyzeBtn.disabled = false;
            this.state.isProcessing = false;
        }
    }

    displayResults(disease) {
        // Show results section with animation
        this.elements.resultsSection.style.display = 'block';
        setTimeout(() => {
            this.elements.resultsSection.style.opacity = '1';
            this.elements.resultsSection.style.transform = 'translateY(0)';
        }, 10);
        
        // Scroll to results
        this.elements.resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });

        // Update disease info
        this.elements.diseaseName.textContent = disease.name;
        this.elements.diseaseDescription.textContent = disease.description;

        // Animate confidence meter
        setTimeout(() => {
            this.elements.confidenceFill.style.width = `${disease.confidence}%`;
            this.elements.confidenceText.textContent = `${disease.confidence}% Confidence`;
        }, 300);

        // Update disease details
        this.elements.diseaseDetails.innerHTML = `
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem;">
                <div>
                    <h4 style="color: var(--warning-red); margin-bottom: 0.5rem;">
                        <i class="fas fa-exclamation-triangle"></i> Symptoms
                    </h4>
                    <ul style="padding-left: 1.5rem;">
                        ${disease.symptoms.map(s => `<li>${s}</li>`).join('')}
                    </ul>
                </div>
                <div>
                    <h4 style="color: var(--primary-green); margin-bottom: 0.5rem;">
                        <i class="fas fa-leaf"></i> Affected Crops
                    </h4>
                    <p>${disease.affectedCrops ? disease.affectedCrops.join(', ') : 'Multiple crops'}</p>
                    
                    <h4 style="color: var(--info-blue); margin-top: 1rem; margin-bottom: 0.5rem;">
                        <i class="fas fa-thermometer-half"></i> Risk Level
                    </h4>
                    <span style="padding: 0.25rem 1rem; border-radius: 8px; 
                          background: ${this.getRiskColor(disease.riskLevel)}; color: white; font-weight: 600;">
                        ${disease.riskLevel}
                    </span>
                </div>
            </div>
        `;

        // Update treatment solutions
        this.elements.treatmentGrid.innerHTML = `
            <div class="treatment-card organic">
                <h4><i class="fas fa-seedling"></i> Organic Treatment</h4>
                <ul style="margin-top: 1rem; padding-left: 1.5rem;">
                    ${disease.organicTreatment ? 
                      disease.organicTreatment.map(t => `<li>${t}</li>`).join('') : 
                      '<li>No organic treatment required</li>'}
                </ul>
            </div>
            <div class="treatment-card chemical">
                <h4><i class="fas fa-flask"></i> Chemical Treatment</h4>
                <ul style="margin-top: 1rem; padding-left: 1.5rem;">
                    ${disease.chemicalTreatment ? 
                      disease.chemicalTreatment.map(t => `<li>${t}</li>`).join('') : 
                      '<li>Chemical treatment not recommended</li>'}
                </ul>
                ${disease.chemicalTreatment ? 
                  '<p style="margin-top: 1rem; font-size: 0.9rem; color: #666;"><i class="fas fa-exclamation-circle"></i> Always follow safety instructions</p>' : ''}
            </div>
            <div class="treatment-card prevention">
                <h4><i class="fas fa-shield-alt"></i> Preventive Measures</h4>
                <ul style="margin-top: 1rem; padding-left: 1.5rem;">
                    ${disease.prevention.map(p => `<li>${p}</li>`).join('')}
                </ul>
            </div>
        `;

        // Update preventive measures
        this.elements.preventiveMeasures.innerHTML = `
            <ul style="padding-left: 1.5rem;">
                ${disease.prevention.map(p => `<li>${p}</li>`).join('')}
            </ul>
        `;

        // Update reference images
        this.elements.referenceImages.innerHTML = (disease.referenceImages || []).map((img, index) => `
            <div class="disease-card">
                <div class="disease-image">
                    <img src="${img}" alt="Reference ${index + 1}" loading="lazy">
                </div>
                <div class="disease-info">
                    <p><strong>Reference Image ${index + 1}</strong></p>
                    <p style="font-size: 0.9rem; color: #666;">Similar appearance for comparison</p>
                </div>
            </div>
        `).join('');

        // this.showToast('Analysis complete! Check results below.', 'success'); // Moved to analyzeImage
    }

    getRiskColor(risk) {
        if (!risk) return 'var(--primary-green)';
        switch(risk.toLowerCase()) {
            case 'high': return 'var(--warning-red)';
            case 'medium': return 'var(--sun-yellow)';
            case 'low': return 'var(--accent-green)';
            default: return 'var(--primary-green)';
        }
    }

    useCamera() {
        // For mobile devices, trigger camera
        if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
            this.elements.fileInput.setAttribute('capture', 'environment');
            this.elements.fileInput.click();
        } else {
            this.showToast('Camera not available on this device', 'error');
        }
    }

    showDiseaseDetails(diseaseId) {
        const disease = this.diseases[diseaseId] || this.diseases.tomato_early_blight;
        // Transform for display if needed, but here simple mapping
        const diseaseForDisplay = {
             name: disease.name,
             description: disease.description,
             confidence: disease.confidence,
             symptoms: disease.symptoms,
             organicTreatment: disease.organicTreatment,
             chemicalTreatment: disease.chemicalTreatment,
             prevention: disease.prevention,
             riskLevel: disease.riskLevel,
             affectedCrops: disease.affectedCrops,
             referenceImages: disease.referenceImages
        };
        this.displayResults(diseaseForDisplay);
    }

    showToast(message, type = 'info') {
        const toastId = ++this.state.toastId;
        
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.id = `toast-${toastId}`;
        
        const icon = type === 'success' ? 'fa-check-circle' : 
                    type === 'error' ? 'fa-exclamation-circle' : 
                    'fa-info-circle';
        
        toast.innerHTML = `
            <i class="fas ${icon}"></i>
            <div>
                <div style="font-weight: 600;">${type.charAt(0).toUpperCase() + type.slice(1)}</div>
                <div style="font-size: 0.9rem;">${message}</div>
            </div>
            <button onclick="this.parentElement.remove()" style="background: none; border: none; color: #666; cursor: pointer; margin-left: auto;">
                <i class="fas fa-times"></i>
            </button>
        `;
        
        this.toastContainer.appendChild(toast);
        
        // Show toast with animation
        setTimeout(() => {
            toast.classList.add('show');
        }, 10);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => {
                if (toast.parentNode) {
                    toast.parentNode.removeChild(toast);
                }
            }, 300);
        }, 5000);
    }

    showFAQ() {
        this.elements.faqModal.style.display = 'flex';
    }

    hideModal() {
        this.elements.faqModal.style.display = 'none';
    }

    showContact() {
        this.showToast('Contact: support@farmguard.ai | 1800-123-4567', 'info');
    }
}

// Initialize the application
let detector;

document.addEventListener('DOMContentLoaded', () => {
    detector = new PlantDiseaseDetector();
    
    // Make detector globally available for onclick handlers
    window.detector = detector;
    
    // Add smooth animations for stats
    setTimeout(() => {
        document.querySelectorAll('.stat').forEach((stat, index) => {
            setTimeout(() => {
                stat.style.opacity = '1';
                stat.style.transform = 'translateY(0)';
            }, index * 200);
        });
    }, 500);
});

// Global functions for HTML onclick handlers
function showFAQ() {
    if (detector) detector.showFAQ();
}

function showContact() {
    if (detector) detector.showContact();
}

function closeModal() {
    if (detector) detector.hideModal();
}
