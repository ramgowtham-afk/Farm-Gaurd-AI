"""
FarmGuard AI - Plant Disease Detection Backend
Using Random Forest Algorithm for Edge AI Deployment
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import numpy as np
import cv2
from PIL import Image
import io
import pickle
import os
from datetime import datetime
import logging
from typing import Dict, List

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="FarmGuard AI API",
    description="Edge AI-powered plant disease detection system",
    version="1.0.0"
)

# CORS middleware for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Disease database with comprehensive information
DISEASE_DATABASE = {
    "Tomato_Early_blight": {
        "name": "Tomato Early Blight",
        "description": "Fungal disease causing dark spots with target-like concentric rings on leaves",
        "symptoms": [
            "Dark brown spots with concentric rings (bull's-eye pattern)",
            "Yellowing of lower leaves progressing upward",
            "Leaf curling, wilting and premature dropping",
            "Lesions on stems and fruit near the calyx"
        ],
        "causes": [
            "Alternaria solani fungus",
            "Warm humid weather (75-85°F with high humidity)",
            "Poor air circulation in dense plantings",
            "Infected plant debris left in soil from previous season"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Tomato", "Potato", "Eggplant", "Pepper"]
    },
    "Tomato_Late_blight": {
        "name": "Tomato Late Blight",
        "description": "Highly destructive disease causing rapid plant collapse in wet conditions",
        "symptoms": [
            "Water-soaked greasy-looking lesions on leaves",
            "White fuzzy fungal growth on leaf undersides",
            "Rapid browning and death of entire plant sections",
            "Brown firm lesions on green and ripe fruits"
        ],
        "causes": [
            "Phytophthora infestans pathogen (same as Irish Potato Famine)",
            "Cool wet weather (60-70°F with rain/fog)",
            "High relative humidity above 90%",
            "Contaminated seed potatoes or infected transplants"
        ],
        "risk_level": "High",
        "affected_crops": ["Tomato", "Potato"]
    },
    "Tomato_Leaf_Mold": {
        "name": "Tomato Leaf Mold",
        "description": "Fungal disease causing yellow spots on upper leaf surfaces",
        "symptoms": [
            "Pale yellow spots on upper leaf surfaces",
            "Olive-green to grayish-purple fuzzy growth on undersides",
            "Leaves curl upward and become brittle",
            "Reduced fruit production in severe cases"
        ],
        "causes": [
            "Passalora fulva fungus (formerly Fulvia fulva)",
            "High humidity above 85% in greenhouse conditions",
            "Poor ventilation and air circulation",
            "Extended leaf wetness periods"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Tomato"]
    },
    "Tomato_Septoria_leaf_spot": {
        "name": "Tomato Septoria Leaf Spot",
        "description": "Common fungal disease with numerous small circular spots",
        "symptoms": [
            "Numerous small circular spots (1/16 to 1/4 inch)",
            "Gray or tan centers with dark brown margins",
            "Tiny black dots (fruiting bodies) in spot centers",
            "Lower leaves affected first, progressing upward"
        ],
        "causes": [
            "Septoria lycopersici fungus",
            "Warm wet weather with temperatures 60-80°F",
            "Splashing water from rain or overhead irrigation",
            "Infected crop debris harboring spores"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Tomato"]
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "name": "Two-Spotted Spider Mite",
        "description": "Tiny arachnid pests causing stippling and webbing on leaves",
        "symptoms": [
            "Fine yellow or white stippling on leaves",
            "Fine silky webbing on undersides of leaves",
            "Leaves appear dusty or bronzed",
            "Severe infestations cause leaf drop and reduced yields"
        ],
        "causes": [
            "Tetranychus urticae mites",
            "Hot dry conditions favor rapid reproduction",
            "Over-fertilization causing lush susceptible growth",
            "Broad-spectrum pesticides killing natural predators"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Tomato", "Cucumber", "Bean", "Strawberry", "Many others"]
    },
    "Tomato_Target_Spot": {
        "name": "Tomato Target Spot",
        "description": "Fungal disease causing concentric ring patterns on leaves and fruit",
        "symptoms": [
            "Brown spots with concentric rings on leaves",
            "Lesions on stems and petioles causing stem girdling",
            "Fruit spots starting as small dark specks",
            "Severe defoliation in humid conditions"
        ],
        "causes": [
            "Corynespora cassiicola fungus",
            "Warm humid weather with frequent rainfall",
            "Poor sanitation with infected crop debris",
            "Overhead irrigation increasing leaf wetness"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Tomato", "Pepper", "Cucumber"]
    },
    "Tomato_Bacterial_spot": {
        "name": "Tomato Bacterial Spot",
        "description": "Bacterial disease causing small dark lesions on leaves and fruit",
        "symptoms": [
            "Small dark brown to black spots on leaves",
            "Spots may have yellow halos around them",
            "Raised corky spots on green fruit",
            "Severe leaf drop exposing fruit to sunscald"
        ],
        "causes": [
            "Xanthomonas bacteria (4 species)",
            "Warm wet conditions (75-86°F)",
            "Contaminated seeds or transplants",
            "Splashing rain or irrigation water"
        ],
        "risk_level": "High",
        "affected_crops": ["Tomato", "Pepper"]
    },
    "Tomato_mosaic_virus": {
        "name": "Tomato Mosaic Virus",
        "description": "Viral disease causing mottled discoloration and plant stunting",
        "symptoms": [
            "Mottled light and dark green mosaic pattern on leaves",
            "Distorted narrow leaves (fern-like appearance)",
            "Stunted plant growth with reduced yields",
            "Uneven fruit ripening with brown streaks internally"
        ],
        "causes": [
            "Tomato mosaic virus (ToMV) - highly stable virus",
            "Mechanical transmission through handling",
            "Contaminated tools and equipment",
            "Can survive in dried plant material for years"
        ],
        "risk_level": "High",
        "affected_crops": ["Tomato", "Pepper", "Tobacco"]
    },
    "Tomato_Yellow_Leaf_Curl_Virus": {
        "name": "Tomato Yellow Leaf Curl Virus",
        "description": "Devastating whitefly-transmitted viral disease",
        "symptoms": [
            "Severe upward leaf curling and cupping",
            "Yellow leaf margins progressing inward",
            "Extreme stunting of entire plant",
            "Little to no fruit production"
        ],
        "causes": [
            "TYLCV virus transmitted by whiteflies (Bemisia tabaci)",
            "Cannot be transmitted by seeds or mechanical means",
            "Warm climates favor whitefly populations",
            "Infected transplants spreading disease"
        ],
        "risk_level": "High",
        "affected_crops": ["Tomato"]
    },
    "Potato_Early_blight": {
        "name": "Potato Early Blight",
        "description": "Common fungal disease reducing potato yields significantly",
        "symptoms": [
            "Dark brown spots with concentric rings on leaves",
            "Lower older leaves affected first",
            "Shallow dry rot lesions on tubers",
            "Can cause 20-30% yield reduction"
        ],
        "causes": [
            "Alternaria solani fungus",
            "Warm humid conditions (75-85°F)",
            "Plant stress from nitrogen deficiency",
            "Infected seed tubers or crop debris"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Potato", "Tomato"]
    },
    "Potato_Late_blight": {
        "name": "Potato Late Blight",
        "description": "Most destructive potato disease - caused Irish Potato Famine",
        "symptoms": [
            "Water-soaked lesions on leaves turning brown-black",
            "White fuzzy growth on leaf undersides in humid weather",
            "Rapid progression destroying entire fields in days",
            "Firm brown rot spreading through tubers"
        ],
        "causes": [
            "Phytophthora infestans pathogen",
            "Cool wet weather (50-70°F) with rain/fog",
            "Airborne spores can travel miles",
            "Infected seed potatoes"
        ],
        "risk_level": "High",
        "affected_crops": ["Potato", "Tomato"]
    },
    "Pepper_bell_Bacterial_spot": {
        "name": "Pepper Bacterial Spot",
        "description": "Bacterial disease causing leaf and fruit lesions",
        "symptoms": [
            "Small raised spots on leaves and fruit",
            "Spots have water-soaked margins initially",
            "Fruit lesions are raised and corky",
            "Severe defoliation reducing yields"
        ],
        "causes": [
            "Xanthomonas bacteria species",
            "Warm wet conditions favor spread",
            "Contaminated seeds primary source",
            "Splashing water spreads bacteria"
        ],
        "risk_level": "Medium",
        "affected_crops": ["Pepper", "Tomato"]
    },
    "healthy": {
        "name": "Healthy Plant",
        "description": "No disease detected - plant is in optimal health condition",
        "symptoms": [
            "Vibrant uniform green coloration",
            "Strong upright growth habit",
            "Normal leaf size and shape",
            "Active growth with healthy new shoots"
        ],
        "causes": [],
        "risk_level": "None",
        "affected_crops": ["All crops"]
    }
}

# Treatment recommendations database
TREATMENT_DATABASE = {
    "Tomato_Early_blight": {
        "organic": [
            "Apply neem oil spray (2 tablespoons per gallon) every 7-10 days",
            "Use baking soda spray (1 tablespoon per gallon + dish soap)",
            "Apply copper-based organic fungicides weekly",
            "Remove and destroy infected leaves immediately - do not compost"
        ],
        "chemical": [
            "Chlorothalonil (Daconil) - Apply at first sign, repeat every 7-10 days",
            "Mancozeb - Effective preventive fungicide, apply before symptoms",
            "Azoxystrobin - Systemic protection, alternate with contact fungicides"
        ],
        "prevention": [
            "Practice strict 3-year crop rotation (no tomatoes/potatoes/peppers)",
            "Space plants 24-36 inches apart for air circulation",
            "Water at soil level in morning - avoid wetting foliage",
            "Remove all plant debris at season end and destroy",
            "Use disease-resistant varieties when available",
            "Apply mulch to prevent soil splash onto leaves"
        ]
    },
    "Tomato_Late_blight": {
        "organic": [
            "Copper fungicides as preventive - NOT curative",
            "Remove infected plants immediately and bag/destroy",
            "Apply Bacillus subtilis biological fungicide preventively",
            "Improve drainage to reduce leaf wetness duration"
        ],
        "chemical": [
            "Chlorothalonil - Best as preventive before infection",
            "Metalaxyl-M + Mancozeb (Ridomil Gold) - Systemic + contact",
            "Famoxadone + Cymoxanil (Tanos) - Acts on multiple stages",
            "Mandipropamid (Revus) - Highly effective, newer chemistry"
        ],
        "prevention": [
            "Use only certified disease-free seed potatoes/transplants",
            "Monitor weather for late blight favorable conditions (60-70°F + wet)",
            "Practice 3-4 year crop rotation minimum",
            "Ensure good field drainage - avoid low wet areas",
            "Scout fields 2-3 times weekly during high-risk periods",
            "Destroy volunteer potato plants between seasons",
            "Apply preventive fungicides before infection appears"
        ]
    },
    "Tomato_Leaf_Mold": {
        "organic": [
            "Improve greenhouse ventilation immediately",
            "Reduce humidity below 85% with fans and vents",
            "Apply sulfur dust or wettable sulfur spray",
            "Remove severely infected lower leaves"
        ],
        "chemical": [
            "Chlorothalonil - Effective contact fungicide",
            "Mancozeb - Good preventive protection",
            "Azoxystrobin - Systemic option for resistance management"
        ],
        "prevention": [
            "Plant resistant varieties (many available)",
            "Maintain greenhouse humidity below 85%",
            "Space plants for maximum air movement",
            "Remove lower leaves that touch soil",
            "Water early in day so foliage dries quickly",
            "Sanitize greenhouse between crops"
        ]
    },
    "Tomato_Septoria_leaf_spot": {
        "organic": [
            "Remove infected lower leaves as soon as spotted",
            "Apply copper-based fungicides weekly",
            "Use neem oil spray as preventive",
            "Mulch heavily to prevent soil splash"
        ],
        "chemical": [
            "Chlorothalonil (Daconil) - Very effective contact fungicide",
            "Mancozeb - Good broad-spectrum protection",
            "Azoxystrobin - For severe infections"
        ],
        "prevention": [
            "Stake/cage plants for air circulation and to keep foliage off ground",
            "Apply thick mulch layer (3-4 inches) around base",
            "Use drip irrigation instead of overhead watering",
            "Space plants 24-36 inches apart minimum",
            "Practice 3-year rotation away from tomato family",
            "Remove all crop debris at end of season",
            "Start preventive fungicide program if disease was present previously"
        ]
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "organic": [
            "Spray plants forcefully with water to dislodge mites",
            "Apply neem oil or horticultural oil spray",
            "Release predatory mites (Phytoseiulus persimilis)",
            "Use insecticidal soap on undersides of leaves"
        ],
        "chemical": [
            "Abamectin (Agri-Mek) - Effective against mites",
            "Bifenazate (Acramite) - Specific for spider mites",
            "Rotate different modes of action to prevent resistance"
        ],
        "prevention": [
            "Avoid over-fertilizing (lush growth attracts mites)",
            "Maintain adequate soil moisture - drought stress invites mites",
            "Preserve natural predators - avoid broad-spectrum insecticides",
            "Monitor undersides of leaves weekly with hand lens",
            "Keep area weed-free - many weeds harbor mites",
            "Dust on leaves attracts mites - rinse foliage periodically"
        ]
    },
    "Tomato_Target_Spot": {
        "organic": [
            "Remove and destroy infected plant material",
            "Apply copper-based fungicides",
            "Improve air circulation around plants",
            "Reduce leaf wetness duration"
        ],
        "chemical": [
            "Chlorothalonil - Effective contact fungicide",
            "Azoxystrobin + Difenoconazole - Combination product",
            "Mancozeb - Preventive protection"
        ],
        "prevention": [
            "Plant in well-drained locations with good air flow",
            "Space plants adequately (24-36 inches)",
            "Use drip irrigation rather than overhead",
            "Remove crop debris promptly after harvest",
            "Rotate crops for 3 years minimum",
            "Apply preventive fungicides in humid climates"
        ]
    },
    "Tomato_Bacterial_spot": {
        "organic": [
            "Apply copper-based bactericides",
            "Remove and destroy infected plants if severe",
            "Use Bacillus subtilis biological products",
            "Avoid working with plants when wet"
        ],
        "chemical": [
            "Copper hydroxide (Kocide) + Mancozeb - Standard treatment",
            "Acibenzolar-S-methyl (Actigard) - Activates plant defenses",
            "Rotate with different modes of action"
        ],
        "prevention": [
            "Use only certified disease-free seeds and transplants",
            "Avoid overhead irrigation completely",
            "Do not work in fields when plants are wet",
            "Practice 3-year crop rotation",
            "Disinfect tools between plants",
            "Plant resistant varieties when available",
            "Apply copper preventively in warm wet weather"
        ]
    },
    "Tomato_mosaic_virus": {
        "organic": [
            "NO CURE - Remove and destroy infected plants immediately",
            "Wash hands with soap and water frequently",
            "Disinfect all tools with 10% bleach solution",
            "Do not smoke near plants (tobacco can carry virus)"
        ],
        "chemical": [
            "NO CHEMICAL CONTROL - This is a virus",
            "Focus entirely on prevention and sanitation"
        ],
        "prevention": [
            "Plant resistant varieties (many available with ToMV resistance)",
            "Purchase only certified disease-free transplants",
            "Disinfect tools, stakes, and equipment between uses",
            "Wash hands before and after handling plants",
            "Avoid tobacco use near tomato plants",
            "Remove and bag infected plants - do not compost",
            "Control aphids that may spread virus"
        ]
    },
    "Tomato_Yellow_Leaf_Curl_Virus": {
        "organic": [
            "NO CURE - Remove infected plants to prevent spread",
            "Control whitefly populations aggressively",
            "Use reflective mulches to deter whiteflies",
            "Apply neem oil to reduce whitefly feeding"
        ],
        "chemical": [
            "NO DIRECT CONTROL - Focus on whitefly management",
            "Imidacloprid (soil drench) - Systemic insecticide for whiteflies",
            "Spiromesifen - Controls whitefly nymphs",
            "Pyriproxyfen - Insect growth regulator"
        ],
        "prevention": [
            "Plant resistant/tolerant varieties (critical in TYLCV areas)",
            "Use 50-mesh screening on greenhouse vents to exclude whiteflies",
            "Apply reflective plastic mulches",
            "Remove infected plants immediately",
            "Control weeds that harbor whiteflies",
            "Avoid planting near previous infected crops",
            "Use whitefly-free transplants only",
            "Time plantings to avoid peak whitefly populations"
        ]
    },
    "Potato_Early_blight": {
        "organic": [
            "Apply copper fungicides weekly starting when plants are 6 inches tall",
            "Use Bacillus subtilis biological fungicide",
            "Remove infected lower leaves",
            "Ensure adequate nitrogen fertility"
        ],
        "chemical": [
            "Chlorothalonil (Bravo) - Standard treatment",
            "Azoxystrobin (Quadris) - Systemic protection",
            "Boscalid (Endura) - SDHI fungicide",
            "Alternate fungicide classes to manage resistance"
        ],
        "prevention": [
            "Practice 3-4 year crop rotation",
            "Plant certified disease-free seed potatoes",
            "Maintain adequate nitrogen fertility (avoid deficiency)",
            "Hill plants properly to prevent tuber exposure",
            "Destroy cull piles and volunteer plants",
            "Begin preventive fungicide program early",
            "Harvest when tubers are mature with set skins"
        ]
    },
    "Potato_Late_blight": {
        "organic": [
            "Copper fungicides (limited effectiveness)",
            "Destroy infected plants immediately - critical",
            "Hill soil over seed pieces deeply",
            "DO NOT harvest tubers from infected fields for 2-3 weeks"
        ],
        "chemical": [
            "Chlorothalonil - Preventive only, not curative",
            "Cymoxanil + Famoxadone (Tanos) - Fast-acting",
            "Fluazinam (Omega) - Excellent late blight control",
            "Mandipropamid (Revus) - Highly effective new chemistry",
            "Apply before infection in 7-10 day intervals during high risk"
        ],
        "prevention": [
            "Use certified disease-free seed potatoes ONLY",
            "Monitor late blight forecasting systems (e.g., BlightCast)",
            "Scout fields multiple times weekly in cool wet weather",
            "Destroy volunteer potato plants immediately",
            "Destroy cull piles away from production fields",
            "Ensure excellent field drainage",
            "Begin preventive fungicides before infection",
            "Kill vines 2 weeks before harvest to protect tubers",
            "Do not harvest in wet soil conditions"
        ]
    },
    "Pepper_bell_Bacterial_spot": {
        "organic": [
            "Apply copper bactericides + mancozeb",
            "Remove severely infected plants",
            "Use biological products with Bacillus subtilis",
            "Avoid working in wet fields"
        ],
        "chemical": [
            "Copper hydroxide + Mancozeb - Standard combination",
            "Acibenzolar-S-methyl (Actigard) - SAR inducer",
            "Streptomycin (where registered) - Antibiotic"
        ],
        "prevention": [
            "Use only disease-free certified seed and transplants",
            "Practice minimum 3-year crop rotation",
            "Use drip irrigation exclusively",
            "Avoid field work when plants are wet from dew or rain",
            "Disinfect tools and equipment regularly",
            "Plant resistant varieties",
            "Apply copper sprays preventively",
            "Remove and destroy crop debris after harvest"
        ]
    },
    "healthy": {
        "organic": [
            "Continue regular monitoring for early disease detection",
            "Maintain soil health with compost and organic matter",
            "Practice crop rotation to prevent soil-borne diseases"
        ],
        "chemical": [
            "No chemical treatments needed for healthy plants",
            "Focus on preventive practices"
        ],
        "prevention": [
            "Continue current good management practices",
            "Ensure balanced fertilization - avoid excess nitrogen",
            "Maintain proper plant spacing for air circulation",
            "Water consistently to avoid plant stress",
            "Scout plants weekly for pest and disease issues",
            "Remove weeds that compete for resources",
            "Test soil annually and adjust pH/nutrients as needed",
            "Maintain equipment in good condition"
        ]
    }
}

# Global model variable
model = None
model_loaded = False
classes = []

def load_model():
    """Load the trained Random Forest model"""
    global model, model_loaded, classes
    
    model_path = "models/plant_disease_model.pkl"
    
    if os.path.exists(model_path):
        try:
            with open(model_path, 'rb') as f:
                loaded_data = pickle.load(f)
            
            # Handle both dictionary format (from train_model.py) and direct model format
            if isinstance(loaded_data, dict):
                model = loaded_data.get('model')
                logger.info(f"Model loaded from dictionary format")
                if 'classes' in loaded_data:
                    classes = loaded_data['classes']
                    logger.info(f"Model trained on {len(classes)} classes")
            else:
                model = loaded_data
                logger.info("Model loaded in direct format")
            
            if model is None:
                raise ValueError("Model object is None after loading")
                
            model_loaded = True
            logger.info("Model loaded successfully!")
            return True
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            model_loaded = False
            return False
    else:
        logger.warning("Model file not found. Please train the model first.")
        model_loaded = False
        return False

def extract_features(image: np.ndarray) -> np.ndarray:
    """
    Extract features from plant leaf image matching train_model.py (56 features)
    1. HSV histogram (48)
    2. Grayscale statistics (4)
    3. Edge features (2)
    4. Texture via Laplacian (2)
    """
    try:
        # Resize image to standard size
        img_resized = cv2.resize(image, (128, 128))
        
        # Convert to color spaces
        gray = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(img_resized, cv2.COLOR_BGR2HSV)
        
        features = []
        
        # 1. HSV histogram (48 features)
        for i in range(3):
            # Calculate 16-bin histogram for each channel
            hist = cv2.calcHist([hsv], [i], None, [16], [0, 256])
            features.extend(hist.flatten())
        
        # 2. Grayscale statistics (4 features)
        features.extend([
            np.mean(gray),
            np.std(gray),
            np.min(gray),
            np.max(gray)
        ])
        
        # 3. Edge features (2 features)
        edges = cv2.Canny(gray, 100, 200)
        features.extend([
            np.mean(edges),
            np.sum(edges > 0)
        ])
        
        # 4. Texture via Laplacian (2 features)
        lap = cv2.Laplacian(gray, cv2.CV_64F)
        features.extend([
            np.mean(np.abs(lap)),
            np.var(lap)
        ])
        
        # Convert to numpy array and reshape for prediction (1 sample, n features)
        feature_vector = np.array(features, dtype=np.float32).reshape(1, -1)
        
        logger.info(f"Extracted {len(features)} features from image (Expected: 56)")
        return feature_vector
        
    except Exception as e:
        logger.error(f"Error extracting features: {e}")
        raise

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    logger.info("Starting FarmGuard AI Backend...")
    load_model()

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "FarmGuard AI - Plant Disease Detection API",
        "version": "1.0.0",
        "status": "running",
        "model_loaded": model_loaded
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model_loaded,
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/detections/analyze")
async def analyze_plant_image(image: UploadFile = File(...)):
    """
    Analyze plant image for disease detection
    Returns: Disease prediction with confidence and treatment recommendations
    """
    
    if not model_loaded:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first."
        )
    
    try:
        # Read and validate image
        contents = await image.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            raise HTTPException(status_code=400, detail="Invalid image file")
        
        logger.info(f"Processing image: {image.filename}")
        
        # Extract features
        features = extract_features(img)
        
        # Make prediction
        prediction_idx = int(model.predict(features)[0])
        probabilities = model.predict_proba(features)[0]
        confidence = float(np.max(probabilities) * 100)
        
        # Map index to disease name
        if len(classes) > 0 and prediction_idx < len(classes):
            disease_key = str(classes[prediction_idx])
        else:
            disease_key = str(prediction_idx)
            
        logger.info(f"Prediction: Index={prediction_idx}, Class={disease_key}, Confidence={confidence:.2f}%")
        
        # Get disease information
        disease_info = DISEASE_DATABASE.get(disease_key, DISEASE_DATABASE["healthy"])
        treatment_info = TREATMENT_DATABASE.get(disease_key, TREATMENT_DATABASE["healthy"])
        
        # Prepare response
        response = {
            "success": True,
            "prediction": disease_key,
            "confidence": confidence,
            "disease": {
                "name": disease_info["name"],
                "description": disease_info["description"],
                "symptoms": disease_info["symptoms"],
                "causes": disease_info.get("causes", []),
                "risk_level": disease_info["risk_level"],
                "affected_crops": disease_info["affected_crops"]
            },
            "treatments": {
                "organic": treatment_info["organic"],
                "chemical": treatment_info["chemical"]
            },
            "prevention": treatment_info["prevention"],
            "timestamp": datetime.now().isoformat(),
            "reference_images": [
                "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?w=600",
                "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=600"
            ]
        }
        
        # Final response ready
        
        return JSONResponse(content=response)
        
    except Exception as e:
        logger.error(f"Error processing image: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@app.get("/api/diseases")
async def get_diseases():
    """Get list of all diseases in database"""
    diseases = []
    for key, info in DISEASE_DATABASE.items():
        diseases.append({
            "id": key,
            "name": info["name"],
            "description": info["description"],
            "risk_level": info["risk_level"]
        })
    return {"diseases": diseases}

@app.get("/api/diseases/{disease_id}")
async def get_disease_details(disease_id: str):
    """Get detailed information about a specific disease"""
    if disease_id not in DISEASE_DATABASE:
        raise HTTPException(status_code=404, detail="Disease not found")
    
    disease_info = DISEASE_DATABASE[disease_id]
    treatment_info = TREATMENT_DATABASE[disease_id]
    
    return {
        "disease": disease_info,
        "treatments": treatment_info
    }

if __name__ == "__main__":
    # Create models directory if it doesn't exist
    os.makedirs("models", exist_ok=True)
    
    # Run the server
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )