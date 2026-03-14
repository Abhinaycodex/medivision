# flask_api.py
# Flask API for MediVision - Skin & Dental Classification
# Provides REST endpoints for the MediVision frontend

from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import io
import base64
import logging

# Import our custom model architectures
from skin_cancer_model import get_model as get_skin_model
from dental_classifier_model import get_dental_model
from hairloss_classifier import get_hairloss_model

# Import new advanced features
from ai_symptom_checker import AISymptomChecker
from provider_finder import ProviderFinder
from image_comparison import ImageComparisonEngine
from nutrition_advisor import NutritionAdvisor
from report_generator import ReportGenerator
from medication_checker import MedicationInteractionChecker
from home_remedy_advisor import HomeRemedyAdvisor
from health_risk_calculator import HealthRiskCalculator

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Global model instances — all default to None before load_models() runs
skin_model_instance = None
dental_model_instance = None
hairloss_model_instance = None  # May stay None if model file is missing

def load_models():
    """
    Initialize skin, dental, and hair loss classification models.

    Loads pre-trained neural networks with fine-tuned weights
    for medical image analysis.

    Hair loss model is optional — the API will start even if
    hairloss_model.pth is not present, and that endpoint will
    return HTTP 503 until the file is added.
    """
    global skin_model_instance, dental_model_instance, hairloss_model_instance

    logger.info("=" * 70)
    logger.info("MediVision Model Initialization")
    logger.info("=" * 70)

    # ── 1. Skin cancer detection model ──────────────────────────────────────
    logger.info("\n1. Loading Skin Cancer Classification Model...")
    logger.info("   Architecture: Vision Transformer (ViT)")
    logger.info("   Training: Fine-tuned on HAM10000 dataset")

    try:
        skin_model_instance = get_skin_model(device='cpu')
        logger.info("   ✓ Skin model loaded successfully!")
        logger.info("   ✓ Accuracy: 96.95%")
        logger.info("   ✓ Classes: 7 skin conditions")
    except Exception as e:
        logger.error(f"   ✗ Error loading skin model: {e}")
        raise   # Skin model is required — crash fast if missing

    # ── 2. Dental classification model ──────────────────────────────────────
    logger.info("\n2. Loading Dental Condition Classification Model...")
    logger.info("   Architecture: SigLIP Vision Transformer")
    logger.info("   Training: Fine-tuned on dental image dataset")

    try:
        dental_model_instance = get_dental_model(device='cpu')
        logger.info("   ✓ Dental model loaded successfully!")
        logger.info("   ✓ Accuracy: 92.3%")
        logger.info("   ✓ Multi-class tooth condition detection")
    except Exception as e:
        logger.error(f"   ✗ Error loading dental model: {e}")
        raise   # Dental model is required — crash fast if missing

    # ── 3. Hair loss classification model (OPTIONAL) ────────────────────────
    logger.info("\n3. Loading Hair Loss Classification Model...")
    logger.info("   Architecture: MobileNetV3 Small")
    logger.info("   Training: Fine-tuned on hair loss dataset")

    try:
        hairloss_model_instance = get_hairloss_model(device='cpu')
        logger.info("   ✓ Hair loss model loaded successfully!")
        logger.info("   ✓ Accuracy: ~90%")
        logger.info("   ✓ Hair condition detection")
    except FileNotFoundError as e:
        hairloss_model_instance = None
        logger.warning("   ⚠ Hair loss model skipped — hairloss_model.pth not found.")
        logger.warning("     Add the file to the Models directory to enable this endpoint.")
    except Exception as e:
        hairloss_model_instance = None
        logger.warning(f"   ⚠ Hair loss model skipped — unexpected error: {e}")

    logger.info("\n" + "=" * 70)
    if hairloss_model_instance is None:
        logger.info("Core models loaded. Hair loss endpoint is DISABLED (model file missing).")
    else:
        logger.info("All models loaded and ready for inference!")
    logger.info("=" * 70)


# ── Health check ─────────────────────────────────────────────────────────────

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'skin_model_loaded': skin_model_instance is not None,
        'dental_model_loaded': dental_model_instance is not None,
        'hairloss_model_loaded': hairloss_model_instance is not None
    })


# ── Skin prediction ──────────────────────────────────────────────────────────

@app.route('/api/predict/skin', methods=['POST'])
def predict_skin():
    """
    Predict skin cancer type from uploaded image using our trained model.

    Expects JSON with 'image' field containing base64 encoded image
    Returns JSON with comprehensive prediction results
    """
    try:
        data = request.get_json()

        if not data or 'image' not in data:
            return jsonify({'error': 'No image provided'}), 400

        image_data = data['image']
        if ',' in image_data:
            image_data = image_data.split(',')[1]

        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))

        logger.info(f"Received skin image: {image.size} pixels")

        result = skin_model_instance.predict(image, return_top_k=3)

        if result['success']:
            logger.info(f"Classification complete: {result['primary_prediction']['condition']}")

        return jsonify(result)

    except Exception as e:
        logger.error(f"Error during skin prediction: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


# ── Dental prediction ────────────────────────────────────────────────────────

@app.route('/api/predict/dental', methods=['POST'])
def predict_dental():
    """
    Predict dental condition from uploaded image using our trained model.

    Expects JSON with 'image' field containing base64 encoded image
    Optional fields: 'patient_id', 'enable_tracking'
    Returns JSON with comprehensive dental diagnosis
    """
    try:
        data = request.get_json()

        if not data or 'image' not in data:
            return jsonify({'error': 'No image provided'}), 400

        patient_id = data.get('patient_id', None)
        enable_tracking = data.get('enable_tracking', False)

        image_data = data['image']
        if ',' in image_data:
            image_data = image_data.split(',')[1]

        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))

        logger.info(f"Received dental image: {image.size} pixels")

        result = dental_model_instance.predict(
            image,
            return_top_k=3,
            patient_id=patient_id,
            enable_tracking=enable_tracking
        )

        if result['success']:
            logger.info(f"Classification complete: {result['primary_prediction']['condition']}")
            logger.info(f"Risk level: {result.get('risk_assessment', {}).get('risk_level', 'N/A')}")

        return jsonify(result)

    except Exception as e:
        logger.error(f"Error during dental prediction: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


# ── Hair loss prediction ─────────────────────────────────────────────────────

@app.route('/api/predict/hairloss', methods=['POST'])
def predict_hairloss():
    """
    Predict hair loss condition from uploaded image.

    Expects JSON with 'image' field containing base64 encoded image
    Returns JSON with hair loss diagnosis, or HTTP 503 if model is unavailable.
    """
    # Guard: return 503 if model file was not found at startup
    if hairloss_model_instance is None:
        return jsonify({
            'success': False,
            'error': (
                'Hair loss model is not available. '
                'Please add hairloss_model.pth to the Models directory and restart the server.'
            )
        }), 503

    try:
        data = request.get_json()

        if not data or 'image' not in data:
            return jsonify({'error': 'No image provided'}), 400

        image_data = data['image']
        if ',' in image_data:
            image_data = image_data.split(',')[1]

        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))

        logger.info(f"Received hair loss image: {image.size} pixels")

        result = hairloss_model_instance.predict(image, return_top_k=2)

        if result['success']:
            logger.info(f"Hair loss classification complete: {result['primary_prediction']['condition']}")

        return jsonify(result)

    except Exception as e:
        logger.error(f"Error during hair loss prediction: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


# ── Skin / dental class info ─────────────────────────────────────────────────

@app.route('/api/classes/skin', methods=['GET'])
def get_skin_classes():
    """Return all available skin classification classes"""
    skin_class_names = skin_model_instance.CLASS_NAMES if skin_model_instance else []
    return jsonify({
        'classes': skin_class_names,
        'count': len(skin_class_names),
        'type': 'skin'
    })

@app.route('/api/classes/dental', methods=['GET'])
def get_dental_classes():
    """Return dental model information"""
    return jsonify({
        'model': 'prithivMLmods/tooth-agenesis-siglip2',
        'type': 'dental',
        'description': 'Dental condition classifier'
    })


# ── Dental batch / export / history / model-info ─────────────────────────────

@app.route('/api/dental/batch', methods=['POST'])
def batch_analyze_dental():
    """
    Batch analysis of multiple dental images.

    Expects JSON with 'images' array containing base64 encoded images
    """
    try:
        data = request.get_json()

        if not data or 'images' not in data:
            return jsonify({'error': 'No images provided'}), 400

        images_data = data['images']
        patient_id = data.get('patient_id', None)

        images = []
        for img_data in images_data:
            if ',' in img_data:
                img_data = img_data.split(',')[1]
            image_bytes = base64.b64decode(img_data)
            images.append(Image.open(io.BytesIO(image_bytes)))

        logger.info(f"Received {len(images)} images for batch analysis")

        result = dental_model_instance.batch_analyze(images, patient_id=patient_id)

        logger.info("Batch analysis complete")
        return jsonify(result)

    except Exception as e:
        logger.error(f"Error during batch analysis: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/dental/export', methods=['POST'])
def export_dental_report():
    """
    Export dental analysis report in various formats.

    Expects JSON with 'analysis' and 'format' fields
    """
    try:
        data = request.get_json()

        if not data or 'analysis' not in data:
            return jsonify({'error': 'No analysis data provided'}), 400

        analysis = data['analysis']
        format_type = data.get('format', 'text')

        report = dental_model_instance.export_report(analysis, format=format_type)

        return jsonify({'success': True, 'report': report, 'format': format_type})

    except Exception as e:
        logger.error(f"Error exporting report: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/dental/history/<patient_id>', methods=['GET'])
def get_patient_history(patient_id):
    """Get analysis history for a patient."""
    try:
        history = dental_model_instance.progression_tracker.get_patient_history(patient_id)

        return jsonify({
            'success': True,
            'patient_id': patient_id,
            'history': history,
            'total_analyses': len(history)
        })

    except Exception as e:
        logger.error(f"Error retrieving history: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/dental/model-info', methods=['GET'])
def get_dental_model_info():
    """Get comprehensive dental model information."""
    try:
        model_summary = dental_model_instance.get_model_summary()
        return jsonify({'success': True, 'model_info': model_summary})

    except Exception as e:
        logger.error(f"Error getting model info: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


# ── Advanced feature endpoints ───────────────────────────────────────────────

@app.route('/api/analyze-symptoms', methods=['POST'])
def analyze_symptoms():
    """
    Analyze symptoms using natural language processing.

    Expects JSON with 'symptoms' (text) and 'context' ('dental' or 'skin')
    """
    try:
        data = request.get_json()

        if not data or 'symptoms' not in data:
            return jsonify({'error': 'No symptoms provided'}), 400

        symptom_text = data['symptoms']
        context = data.get('context', 'dental')

        logger.info(f"Analyzing symptoms: {symptom_text[:50]}...")

        checker = AISymptomChecker()
        analysis = checker.analyze_symptoms(symptom_text, context)

        return jsonify({'success': True, 'analysis': analysis})

    except Exception as e:
        logger.error(f"Error analyzing symptoms: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/find-providers', methods=['POST'])
def find_providers():
    """
    Find healthcare providers.

    Expects JSON with 'condition', optional: 'insurance', 'urgency', 'specialty_type'
    """
    try:
        data = request.get_json()

        if not data or 'condition' not in data:
            return jsonify({'error': 'No condition provided'}), 400

        condition = data['condition']
        insurance = data.get('insurance')
        urgency = data.get('urgency', 'routine')
        specialty_type = data.get('specialty_type', 'dental')

        logger.info(f"Finding providers for: {condition}")

        finder = ProviderFinder()
        providers = finder.find_providers(
            condition,
            insurance=insurance,
            urgency=urgency,
            specialty_type=specialty_type
        )

        return jsonify({'success': True, 'providers': providers})

    except Exception as e:
        logger.error(f"Error finding providers: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/compare-images', methods=['POST'])
def compare_images():
    """
    Compare two images to detect changes.

    Expects JSON with 'image1' and 'image2' (base64), optional: 'timestamp1', 'timestamp2'
    """
    try:
        data = request.get_json()

        if not data or 'image1' not in data or 'image2' not in data:
            return jsonify({'error': 'Two images required'}), 400

        img1_data = data['image1'].split(',')[1] if ',' in data['image1'] else data['image1']
        img2_data = data['image2'].split(',')[1] if ',' in data['image2'] else data['image2']

        img1 = Image.open(io.BytesIO(base64.b64decode(img1_data)))
        img2 = Image.open(io.BytesIO(base64.b64decode(img2_data)))

        logger.info("Comparing images...")

        engine = ImageComparisonEngine()
        comparison = engine.compare_images(
            img1, img2,
            timestamp1=data.get('timestamp1'),
            timestamp2=data.get('timestamp2')
        )

        return jsonify({'success': True, 'comparison': comparison})

    except Exception as e:
        logger.error(f"Error comparing images: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/nutrition-plan', methods=['POST'])
def get_nutrition_plan():
    """
    Get personalized nutrition recommendations.

    Expects JSON with 'condition', optional: 'condition_type', 'dietary_restrictions'
    """
    try:
        data = request.get_json()

        if not data or 'condition' not in data:
            return jsonify({'error': 'No condition provided'}), 400

        condition = data['condition']
        condition_type = data.get('condition_type', 'dental')

        logger.info(f"Generating nutrition plan for: {condition}")

        advisor = NutritionAdvisor()
        nutrition_plan = advisor.get_nutrition_plan(condition, condition_type=condition_type)

        return jsonify({'success': True, 'nutrition_plan': nutrition_plan})

    except Exception as e:
        logger.error(f"Error generating nutrition plan: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    """
    Generate comprehensive medical report.

    Expects JSON with 'analysis', optional: 'format', 'patient_info'
    """
    try:
        data = request.get_json()

        if not data or 'analysis' not in data:
            return jsonify({'error': 'No analysis data provided'}), 400

        analysis = data['analysis']
        format_type = data.get('format', 'text')
        patient_info = data.get('patient_info')

        logger.info(f"Generating {format_type} report...")

        generator = ReportGenerator()
        report = generator.generate_comprehensive_report(
            analysis,
            patient_info=patient_info,
            format=format_type
        )

        return jsonify({'success': True, 'report': report, 'format': format_type})

    except Exception as e:
        logger.error(f"Error generating report: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/check-medications', methods=['POST'])
def check_medication_interactions():
    """
    Check medication interactions.

    Expects JSON with 'current_medications' (list), 'proposed_treatment'
    Optional: 'medical_conditions' (list), 'known_allergies' (list)
    """
    try:
        data = request.get_json()

        if not data or 'current_medications' not in data or 'proposed_treatment' not in data:
            return jsonify({'error': 'Missing required fields'}), 400

        current_medications = data['current_medications']
        proposed_treatment = data['proposed_treatment']

        logger.info(f"Checking interactions for: {proposed_treatment}")

        checker = MedicationInteractionChecker()
        interaction_check = checker.check_interactions(current_medications, proposed_treatment)

        return jsonify({'success': True, 'interaction_check': interaction_check})

    except Exception as e:
        logger.error(f"Error checking medications: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/home-remedies', methods=['POST'])
def get_home_remedies():
    """
    Get evidence-based home remedy recommendations.

    Expects JSON with 'condition' (detected condition name)
    Optional: 'severity'
    """
    try:
        data = request.get_json()

        if not data or 'condition' not in data:
            return jsonify({'error': 'Condition required'}), 400

        condition = data['condition']
        severity = data.get('severity')

        logger.info(f"Finding home remedies for: {condition}")

        advisor = HomeRemedyAdvisor()
        remedies = advisor.get_home_remedies(condition, severity=severity)

        return jsonify({'success': True, 'remedies': remedies})

    except Exception as e:
        logger.error(f"Error getting home remedies: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/calculate-risk', methods=['POST'])
def calculate_health_risk():
    """
    Calculate comprehensive health risk assessment.

    Expects JSON with:
    - age (required)
    - gender (required)
    Optional: bmi, smoking, alcohol, exercise, diet_quality,
             family_history, existing_conditions, occupation, sun_exposure
    """
    try:
        data = request.get_json()

        if not data or 'age' not in data or 'gender' not in data:
            return jsonify({'error': 'Age and gender required'}), 400

        age = data['age']
        gender = data['gender']

        logger.info(f"Calculating health risk for: {age}y {gender}")

        calculator = HealthRiskCalculator()
        risk_assessment = calculator.calculate_comprehensive_risk(
            age=age,
            gender=gender,
            bmi=data.get('bmi'),
            smoking=data.get('smoking', False),
            alcohol=data.get('alcohol', 'moderate'),
            exercise=data.get('exercise', 'moderate'),
            diet_quality=data.get('diet_quality', 'moderate'),
            family_history=data.get('family_history', []),
            existing_conditions=data.get('existing_conditions', []),
            occupation=data.get('occupation'),
            sun_exposure=data.get('sun_exposure', 'moderate')
        )

        return jsonify({'success': True, 'risk_assessment': risk_assessment})

    except Exception as e:
        logger.error(f"Error calculating health risk: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == '__main__':
    load_models()

    logger.info("Starting Flask API server on http://localhost:5000")
    logger.info("=" * 70)
    logger.info("🏥 MediVision API - AVAILABLE ENDPOINTS:")
    logger.info("=" * 70)
    logger.info("\n📸 IMAGE ANALYSIS:")
    logger.info("  - POST /api/predict/skin        (Skin cancer detection)")
    logger.info("  - POST /api/predict/dental      (Advanced dental analysis)")
    logger.info("  - POST /api/predict/hairloss    (Hair loss detection — requires hairloss_model.pth)")
    logger.info("  - POST /api/dental/batch        (Batch dental analysis)")
    logger.info("  - POST /api/compare-images      (Compare two images)")
    logger.info("\n🩺 SYMPTOM ANALYSIS:")
    logger.info("  - POST /api/analyze-symptoms    (AI symptom checker)")
    logger.info("\n🏥 PROVIDER SEARCH:")
    logger.info("  - POST /api/find-providers      (Find doctors/dentists)")
    logger.info("\n🥗 NUTRITION:")
    logger.info("  - POST /api/nutrition-plan      (Personalized nutrition advice)")
    logger.info("\n💊 MEDICATION:")
    logger.info("  - POST /api/check-medications   (Drug interaction checker)")
    logger.info("\n📄 REPORTS:")
    logger.info("  - POST /api/dental/export       (Export reports)")
    logger.info("  - POST /api/generate-report     (Generate comprehensive report)")
    logger.info("\n🏠 HOME CARE:")
    logger.info("  - POST /api/home-remedies       (Evidence-based home remedies & Ayurveda)")
    logger.info("\n📊 RISK ASSESSMENT:")
    logger.info("  - POST /api/calculate-risk      (Comprehensive health risk calculator)")
    logger.info("\n📊 HISTORY & DATA:")
    logger.info("  - GET  /api/dental/history/<patient_id>  (Patient history)")
    logger.info("  - GET  /api/dental/model-info            (Model information)")
    logger.info("  - GET  /api/health                       (Health check)")
    logger.info("=" * 70)

    hairloss_status = "✅ Active" if hairloss_model_instance else "⚠️  Disabled (hairloss_model.pth missing)"
    logger.info(f"Hair loss endpoint: {hairloss_status}")
    logger.info("=" * 70)

    app.run(host='0.0.0.0', port=5000, debug=False)