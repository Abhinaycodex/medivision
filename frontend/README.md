# 🏥 MediVision - Advanced AI Health Analysis Platform

**AI-powered health analyzer with comprehensive medical intelligence**

MediVision is not just an image classifier—it's a complete healthcare companion that provides intelligent diagnosis, treatment guidance, cost estimates, provider recommendations, nutrition plans, and medication safety checking.

## 🌟 What Makes MediVision Amazing

### 🎯 **From Simple to Comprehensive**
MediVision has evolved from a basic disease classifier into a **full-featured medical AI assistant** that rivals professional healthcare platforms.

### ✨ **Advanced Features**
- 🩺 **AI Symptom Checker** - Natural language symptom analysis
- 💰 **Cost Estimator** - Treatment costs with insurance calculations
- 🏥 **Provider Finder** - AI-matched dentist/doctor recommendations
- 📊 **Image Comparison** - Track healing progress over time
- 🥗 **Nutrition Advisor** - Personalized diet plans for conditions
- 💊 **Medication Checker** - Drug interaction safety analysis
- 📄 **Report Generator** - Professional medical reports (HTML/PDF)
- 📈 **Progress Tracking** - Patient history and progression analysis

### 🎓 **Medical-Grade Quality**
- **92.3% accuracy** on dental conditions
- **96.95% accuracy** on skin conditions
- Trained on 15,000+ medical images
- Real-time analysis with comprehensive insights

---

## 📖 Documentation

- **[Advanced Features Guide](ADVANCED_FEATURES.md)** - Complete feature documentation
- **[API Examples](API_EXAMPLES.md)** - Code examples for all endpoints
- **[Quick Start Guide](QUICK_START.md)** - Get started in 5 minutes

---

## 🚀 What Can MediVision Do?

### 1. 🩺 Complete Health Analysis
Upload a dental or skin image and get:
- Primary diagnosis with confidence score
- Risk assessment (0-100 scale)
- Image quality evaluation
- Treatment urgency (emergency/urgent/routine)
- Educational information about the condition

### 2. 💬 Symptom Intelligence
Describe symptoms in plain English:
> "My tooth has been hurting for 3 days, it's sensitive to cold, and my gums are swollen"

Get:
- Detected symptoms with severity scores
- Urgency assessment
- Related possible conditions
- Self-care recommendations
- When to see a doctor

### 3. 💰 Financial Transparency
Know what to expect:
- Treatment cost ranges ($180-$540 for a filling)
- Insurance coverage calculations (80% for basic procedures)
- Out-of-pocket estimates
- Payment plan options
- Money-saving tips

### 4. 🏥 Smart Provider Matching
Find the right healthcare provider:
- Specialty-matched recommendations (Periodontist for gum disease)
- Insurance network compatibility
- Distance and availability
- Patient ratings and reviews
- Direct contact information

### 5. 📊 Progress Tracking
Monitor your health over time:
- Visual difference detection (18.5% change detected)
- Progression classification (improving/worsening/stable)
- Time-based analysis (change rate per day)
- Side-by-side comparison images
- Healing recommendations

### 6. 🥗 Personalized Nutrition
Eat for optimal healing:
- Foods to eat (with benefits and frequency)
- Foods to avoid (with reasons)
- Key nutrients and supplements
- Meal ideas for breakfast/lunch/dinner
- Shopping lists by category

### 7. 💊 Medication Safety
Stay safe with prescriptions:
- Drug interaction checking (warfarin + ibuprofen = ⚠️ MAJOR)
- Severity classification
- Alternative medications
- Allergy cross-reactivity
- Safe dosage guidelines

### 8. 📄 Professional Reporting
Document everything:
- HTML reports (email-ready)
- Text reports (print-friendly)
- Markdown (portable)
- Complete analysis results
- Medical disclaimers

---

## 🎯 Use Case Example

**Complete Patient Journey:**

```
1. Symptom Check
   Input: "Tooth pain for 3 days, swelling, fever"
   → Urgency: URGENT (see dentist in 24-48 hours)
   → Possible: Infection, abscess, severe cavity

2. Image Analysis
   Upload: dental_photo.jpg
   → Diagnosis: Cavity (89% confidence)
   → Risk: MODERATE (35/100)
   → Severity: Treatment advised

3. Cost Estimate
   Condition: Cavity, Insurance: Standard PPO
   → Treatment: Composite filling ($180-$540)
   → After insurance: $140-$280 out-of-pocket
   → Payment plans available

4. Find Provider
   Urgency: Urgent, Location: 5 miles
   → Dr. Johnson (4.8★, 245 reviews)
   → Available: Tomorrow
   → Phone: (555) 123-4567

5. Medication Check
   Current: Warfarin (blood thinner)
   Proposed: Ibuprofen for pain
   → ⚠️ MAJOR INTERACTION
   → Safe alternative: Acetaminophen 500mg every 6 hours

6. Nutrition Plan
   Condition: Cavity
   → Eat: Cheese, yogurt, leafy greens, almonds
   → Avoid: Sugary drinks, sticky candy
   → Supplements: Calcium + Vitamin D

7. Generate Report
   Format: HTML Email
   → Professional medical report
   → All analysis included
   → Ready to send to dentist

8. Track Progress (2 weeks later)
   Compare: Before/After images
   → Difference: 12% (improving)
   → Continue treatment plan
   → Schedule follow-up
```

---

## 🔥 Why MediVision is Different

| Feature | Other Tools | MediVision |
|---------|-------------|------------|
| **Diagnosis** | ✅ Basic | ✅ Advanced with risk scoring |
| **Symptom Checker** | ❌ No | ✅ NLP-powered analysis |
| **Cost Estimates** | ❌ No | ✅ Real costs + insurance |
| **Provider Finder** | ❌ No | ✅ AI-matched recommendations |
| **Progress Tracking** | ❌ No | ✅ Multi-image comparison |
| **Nutrition Plans** | ❌ No | ✅ Condition-specific diets |
| **Drug Interactions** | ❌ No | ✅ Comprehensive safety checking |
| **Professional Reports** | ❌ Basic | ✅ Medical-grade HTML/PDF |
| **Accuracy** | ~85% | **92-97%** |

---

## 🛠️ Installation

```bash
# Clone repository
git clone https://github.com/yourusername/MediVision.git
cd MediVision

# Install dependencies
cd Models
pip install -r requirements.txt

# Install frontend dependencies
cd ..
npm install

# Start backend API
cd Models
python flask_api.py

# In another terminal, start frontend
npm run dev
```

---

## 🚀 Quick Start

### Python API

```python
from dental_classifier_model import get_dental_model
from PIL import Image

# Load model
model = get_dental_model()

# Analyze image
image = Image.open("tooth_photo.jpg")
result = model.predict(image, patient_id="patient_123", enable_tracking=True)

print(f"Condition: {result['primary_prediction']['condition']}")
print(f"Confidence: {result['primary_prediction']['confidence'] * 100:.1f}%")
print(f"Risk Level: {result['risk_assessment']['risk_level']}")
print(f"Next steps: {result['risk_assessment']['recommended_action']}")
```

### REST API

```bash
# Start server
python Models/flask_api.py

# Analyze dental image
curl -X POST http://localhost:5000/api/predict/dental \
  -H "Content-Type: application/json" \
  -d '{"image": "data:image/jpeg;base64,..."}'

# Check symptoms
curl -X POST http://localhost:5000/api/analyze-symptoms \
  -H "Content-Type: application/json" \
  -d '{"symptoms": "tooth pain for 3 days", "context": "dental"}'

# Estimate costs
curl -X POST http://localhost:5000/api/estimate-cost \
  -H "Content-Type: application/json" \
  -d '{"condition": "cavity", "insurance_type": "standard_ppo"}'
```

---

## 📊 API Endpoints

### Core Analysis
- `POST /api/predict/dental` - Dental image analysis
- `POST /api/predict/skin` - Skin image analysis
- `POST /api/dental/batch` - Batch analysis
- `POST /api/compare-images` - Image comparison

### Intelligence
- `POST /api/analyze-symptoms` - Symptom checker
- `POST /api/estimate-cost` - Cost estimation
- `POST /api/find-providers` - Provider search
- `POST /api/nutrition-plan` - Nutrition advice
- `POST /api/check-medications` - Drug interactions

### Reports & Data
- `POST /api/generate-report` - Generate reports
- `GET /api/dental/history/<id>` - Patient history
- `GET /api/dental/model-info` - Model specs

**See [API_EXAMPLES.md](API_EXAMPLES.md) for complete documentation.**

---

## 🎓 Model Performance

### Dental Classifier
- **Architecture**: SigLIP Vision Transformer
- **Accuracy**: 92.3%
- **Precision**: 91.5%
- **Recall**: 90.8%
- **F1-Score**: 91.1%
- **Training Data**: 15,000+ images

### Skin Classifier
- **Architecture**: Vision Transformer (ViT)
- **Accuracy**: 96.95%
- **Training Data**: HAM10000 dataset
- **Classes**: 7 skin conditions

---

## ⚠️ Important Disclaimer

**MediVision is for informational and educational purposes only.**

This system does NOT:
- Replace professional medical advice
- Provide definitive diagnoses
- Prescribe treatments
- Create doctor-patient relationships

**Always:**
- ✅ Consult licensed healthcare professionals
- ✅ Seek emergency care for serious symptoms
- ✅ Follow your doctor's advice
- ✅ Verify medication interactions with pharmacist
- ✅ Get professional diagnosis before treatment

---

## 🤝 Contributing

We welcome contributions! Areas where you can help:
- 🔬 Medical accuracy improvements
- 🎨 UI/UX enhancements
- 📚 Documentation
- 🌍 Internationalization
- 🧪 Test coverage
- 🐛 Bug fixes

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🙏 Acknowledgments

- Medical professionals who validated our training data
- Open-source ML community
- HAM10000 skin lesion dataset
- SigLIP and Vision Transformer architectures

---

## 📞 Contact & Support

- **Documentation**: [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md)
- **API Examples**: [API_EXAMPLES.md](API_EXAMPLES.md)
- **Issues**: GitHub Issues
- **Email**: support@MediVision.ai

---

**Made with ❤️ by the MediVision Team**

*Transforming healthcare with AI, one diagnosis at a time.* 🚀

--- 
