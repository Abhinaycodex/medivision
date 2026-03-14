"""
MediVision Medical Recommendations System
==========================================

Provides condition-specific recommendations, home remedies, and medical advice
for skin and dental conditions detected by our AI models.

DISCLAIMER: This information is for educational purposes only and should not
replace professional medical advice. Always consult healthcare professionals
for proper diagnosis and treatment.

Author: MediVision Team
Date: November 2025
"""

from typing import Dict, List, Optional


class MedicalRecommendations:
    """
    Comprehensive medical recommendation system for detected conditions.
    
    Provides:
    - Immediate actions
    - Home remedies
    - When to see a doctor
    - Prevention tips
    - Treatment options
    """
    
    # Skin condition recommendations
    SKIN_RECOMMENDATIONS = {
        'actinic keratosis': {
            'severity': 'moderate',
            'doctor_urgency': 'Schedule appointment within 1-2 weeks',
            'description': 'Actinic keratosis is a precancerous skin condition caused by sun damage.',
            'immediate_actions': [
                'Protect the affected area from sun exposure',
                'Apply sunscreen (SPF 30+) daily',
                'Avoid picking or scratching the lesion',
                'Take photos to monitor changes'
            ],
            'home_remedies': [
                'Apply aloe vera gel to soothe the area',
                'Use moisturizer to prevent dryness',
                'Wear protective clothing when outdoors',
                'Stay hydrated'
            ],
            'when_to_see_doctor': [
                'Schedule a dermatologist appointment soon',
                'Actinic keratosis can develop into skin cancer',
                'Professional treatment options include cryotherapy, topical medications, or laser therapy'
            ],
            'prevention': [
                'Use broad-spectrum sunscreen daily (SPF 30+)',
                'Wear wide-brimmed hats and protective clothing',
                'Avoid peak sun hours (10 AM - 4 PM)',
                'Get regular skin checks',
                'Avoid tanning beds'
            ],
            'treatment_options': [
                'Cryotherapy (freezing)',
                'Topical medications (5-fluorouracil, imiquimod)',
                'Photodynamic therapy',
                'Chemical peels',
                'Laser treatment'
            ]
        },
        
        'basal cell carcinoma': {
            'severity': 'high',
            'doctor_urgency': '⚠️ URGENT: Schedule appointment within 1-2 days',
            'description': 'Basal cell carcinoma is the most common type of skin cancer, typically caused by sun exposure.',
            'immediate_actions': [
                '⚠️ Contact a dermatologist immediately',
                'Protect the area from sun exposure',
                'Do not attempt to remove or treat on your own',
                'Document with photos',
                'Note any bleeding, changes, or pain'
            ],
            'home_remedies': [
                'Keep the area clean and dry',
                'Apply gentle moisturizer if skin is dry',
                'Avoid irritating the lesion',
                'NO home treatments - requires medical intervention'
            ],
            'when_to_see_doctor': [
                '⚠️ See a dermatologist IMMEDIATELY',
                'This is skin cancer and requires professional treatment',
                'While slow-growing, it needs proper medical attention',
                'Early treatment prevents complications'
            ],
            'prevention': [
                'Daily sunscreen (SPF 50+)',
                'Avoid sun exposure, especially midday',
                'Wear protective clothing and hats',
                'Regular skin cancer screenings',
                'Avoid tanning beds completely'
            ],
            'treatment_options': [
                'Surgical excision (most common)',
                'Mohs surgery (for facial lesions)',
                'Radiation therapy',
                'Topical chemotherapy (selected cases)',
                'Electrodesiccation and curettage'
            ]
        },
        
        'benign keratosis-like lesions': {
            'severity': 'low',
            'doctor_urgency': 'Routine check-up recommended',
            'description': 'Benign keratosis includes harmless growths like seborrheic keratosis - non-cancerous skin lesions.',
            'immediate_actions': [
                'No urgent action needed',
                'Monitor for any changes in size, color, or texture',
                'Avoid picking or scratching',
                'Take photos for comparison'
            ],
            'home_remedies': [
                'Apply moisturizer if area is dry',
                'Use gentle, fragrance-free skincare',
                'Avoid harsh chemicals or exfoliants on the area',
                'Keep area clean with mild soap'
            ],
            'when_to_see_doctor': [
                'Schedule a routine dermatology check-up',
                'Removal is cosmetic and optional',
                'See doctor if it becomes irritated, bleeds, or changes',
                'Can be removed if desired for appearance'
            ],
            'prevention': [
                'Use daily sunscreen',
                'Maintain healthy skin with moisturizer',
                'Gentle skincare routine',
                'Regular skin self-examinations'
            ],
            'treatment_options': [
                'No treatment required (benign)',
                'Cryotherapy for removal (cosmetic)',
                'Electrocautery',
                'Laser removal',
                'Surgical excision (if desired)'
            ]
        },
        
        'dermatofibroma': {
            'severity': 'low',
            'doctor_urgency': 'Optional routine check-up',
            'description': 'Dermatofibroma is a common benign skin nodule, often appearing after minor skin injury.',
            'immediate_actions': [
                'No urgent action needed - this is harmless',
                'Avoid scratching or irritating the bump',
                'Monitor for any unusual changes',
                'It may feel firm and be slightly raised'
            ],
            'home_remedies': [
                'No treatment necessary',
                'Moisturize if skin feels dry',
                'Gentle cleansing with mild soap',
                'Avoid irritation from tight clothing'
            ],
            'when_to_see_doctor': [
                'Only if you want it removed for cosmetic reasons',
                'See doctor if it becomes painful, bleeds, or changes rapidly',
                'Generally left alone as it\'s completely benign'
            ],
            'prevention': [
                'No specific prevention (often occurs after minor injury)',
                'General skin care',
                'Protect skin from trauma'
            ],
            'treatment_options': [
                'No treatment needed (benign)',
                'Surgical excision (cosmetic removal)',
                'Cryotherapy (may lighten but not remove)',
                'Most people choose to leave them alone'
            ]
        },
        
        'melanocytic nevi': {
            'severity': 'low',
            'doctor_urgency': 'Annual skin check recommended',
            'description': 'Melanocytic nevi are common moles - usually harmless but should be monitored.',
            'immediate_actions': [
                'Monitor using the ABCDE rule (Asymmetry, Border, Color, Diameter, Evolving)',
                'Take photos for comparison',
                'Protect from sun exposure',
                'Note any changes in size, shape, or color'
            ],
            'home_remedies': [
                'Apply sunscreen over moles daily',
                'Keep area moisturized',
                'Gentle cleansing',
                'Avoid picking or scratching'
            ],
            'when_to_see_doctor': [
                'Annual full-body skin check',
                'Immediately if mole changes (ABCDE signs)',
                'If it bleeds, itches, or becomes painful',
                'If you have many moles or family history of melanoma'
            ],
            'prevention': [
                'Daily broad-spectrum sunscreen',
                'Protective clothing',
                'Avoid tanning beds',
                'Regular self-examinations',
                'Limit sun exposure'
            ],
            'treatment_options': [
                'Usually no treatment needed',
                'Removal if suspicious changes',
                'Biopsy if concerns about melanoma',
                'Excision for cosmetic reasons',
                'Regular monitoring'
            ]
        },
        
        'melanoma': {
            'severity': 'critical',
            'doctor_urgency': '🚨 EMERGENCY: See doctor within 24-48 hours',
            'description': 'Melanoma is the most dangerous form of skin cancer. Early detection and treatment are critical.',
            'immediate_actions': [
                '🚨 URGENT: Contact dermatologist or oncologist IMMEDIATELY',
                'Do NOT delay - melanoma can spread rapidly',
                'Document with clear photos',
                'Protect area from sun exposure',
                'Note any bleeding, pain, or changes',
                'Prepare list of questions for doctor'
            ],
            'home_remedies': [
                'NO HOME REMEDIES - Requires immediate medical treatment',
                'Keep area clean and protected',
                'Avoid sun exposure',
                'Do not attempt any self-treatment',
                'Focus on getting professional medical care ASAP'
            ],
            'when_to_see_doctor': [
                '🚨 EMERGENCY: See dermatologist/oncologist immediately',
                'This is a medical emergency requiring urgent attention',
                'Early treatment is crucial for survival',
                'May require biopsy, imaging, and staging',
                'Do not wait - schedule emergency appointment today'
            ],
            'prevention': [
                'Strict sun protection (SPF 50+)',
                'Avoid all UV exposure',
                'Monthly self-skin checks',
                'Annual dermatologist visits',
                'Never use tanning beds',
                'Wear UPF clothing'
            ],
            'treatment_options': [
                'Surgical excision with wide margins',
                'Sentinel lymph node biopsy',
                'Immunotherapy',
                'Targeted therapy',
                'Radiation therapy',
                'Chemotherapy (advanced cases)',
                'Clinical trials'
            ]
        },
        
        'vascular lesions': {
            'severity': 'low',
            'doctor_urgency': 'Routine check-up if desired',
            'description': 'Vascular lesions include cherry angiomas, spider veins, and other blood vessel abnormalities - usually harmless.',
            'immediate_actions': [
                'No urgent action needed',
                'Monitor for any changes or bleeding',
                'Avoid trauma to the area',
                'Note if it appeared suddenly or is growing'
            ],
            'home_remedies': [
                'Gentle skincare routine',
                'Avoid hot water on the area',
                'Use mild, fragrance-free products',
                'Apply cold compress if irritated',
                'Keep area moisturized'
            ],
            'when_to_see_doctor': [
                'See doctor if it bleeds frequently',
                'If it grows rapidly or changes appearance',
                'Cosmetic removal is available if desired',
                'Usually benign but get checked for peace of mind'
            ],
            'prevention': [
                'Protect skin from sun damage',
                'Avoid excessive heat exposure',
                'Gentle skin care',
                'Maintain healthy circulation'
            ],
            'treatment_options': [
                'Usually no treatment needed',
                'Laser therapy (cosmetic removal)',
                'Electrocautery',
                'Sclerotherapy (for spider veins)',
                'Most are left untreated'
            ]
        }
    }
    
    # Dental condition recommendations
    DENTAL_RECOMMENDATIONS = {
        'caries': {
            'severity': 'moderate',
            'doctor_urgency': 'Schedule dental appointment within 1-2 weeks',
            'description': 'Dental caries (cavities) are areas of tooth decay caused by bacteria and acid.',
            'immediate_actions': [
                'Brush teeth gently twice daily',
                'Floss around the affected tooth',
                'Rinse with warm salt water',
                'Avoid very hot, cold, or sugary foods',
                'Take over-the-counter pain relief if needed'
            ],
            'home_remedies': [
                'Rinse with warm salt water (1 tsp salt in 8 oz water)',
                'Apply clove oil to the affected area (natural pain relief)',
                'Chew sugar-free gum with xylitol after meals',
                'Oil pulling with coconut oil',
                'Avoid sugary foods and drinks'
            ],
            'when_to_see_doctor': [
                'Schedule dentist appointment within 1-2 weeks',
                'Sooner if experiencing severe pain',
                'Immediate if swelling or fever develops',
                'Cavities won\'t heal on their own - need filling'
            ],
            'prevention': [
                'Brush twice daily with fluoride toothpaste',
                'Floss daily',
                'Limit sugary foods and drinks',
                'Drink water after meals',
                'Regular dental check-ups every 6 months',
                'Use fluoride mouthwash'
            ],
            'treatment_options': [
                'Dental filling (most common)',
                'Fluoride treatment (early stage)',
                'Crown (large cavity)',
                'Root canal (if reaches nerve)',
                'Extraction (severe cases)'
            ]
        },
        
        'cavity': {
            'severity': 'moderate',
            'doctor_urgency': 'Schedule dental appointment within 1-2 weeks',
            'description': 'A cavity is a hole in the tooth caused by decay - requires professional treatment.',
            'immediate_actions': [
                'Maintain good oral hygiene',
                'Rinse mouth after eating',
                'Avoid sticky, sugary foods',
                'Use sensitive toothpaste if painful',
                'Take pain reliever if needed'
            ],
            'home_remedies': [
                'Warm salt water rinses 3-4 times daily',
                'Clove oil application for pain',
                'Avoid temperature extremes',
                'Chew on the opposite side',
                'Hydrogen peroxide diluted rinse (1:1 with water)'
            ],
            'when_to_see_doctor': [
                'Schedule dentist appointment soon',
                'Don\'t delay - cavities worsen over time',
                'Immediate if severe pain, swelling, or abscess',
                'Professional filling is necessary'
            ],
            'prevention': [
                'Brush after every meal if possible',
                'Daily flossing',
                'Reduce sugar intake',
                'Use fluoride products',
                'Dental sealants (ask dentist)',
                'Regular cleanings'
            ],
            'treatment_options': [
                'Composite filling (tooth-colored)',
                'Amalgam filling (silver)',
                'Crown (extensive decay)',
                'Inlay or onlay',
                'Root canal (if needed)'
            ]
        },
        
        'healthy': {
            'severity': 'none',
            'doctor_urgency': 'Continue routine check-ups every 6 months',
            'description': 'Your teeth appear healthy! Keep up the good oral hygiene.',
            'immediate_actions': [
                'Continue current oral hygiene routine',
                'Maintain regular dental visits',
                'Keep up healthy diet',
                'Stay hydrated'
            ],
            'home_remedies': [
                'Brush twice daily for 2 minutes',
                'Floss daily',
                'Use mouthwash',
                'Eat crunchy fruits and vegetables',
                'Drink plenty of water'
            ],
            'when_to_see_doctor': [
                'Routine check-up every 6 months',
                'Professional cleaning twice yearly',
                'Immediately if you notice any changes or pain'
            ],
            'prevention': [
                'Continue current excellent habits',
                'Brush twice daily',
                'Floss daily',
                'Limit sugary foods',
                'Use fluoride toothpaste',
                'Don\'t smoke',
                'Regular dental visits'
            ],
            'treatment_options': [
                'Preventive care only',
                'Regular cleanings',
                'Fluoride treatments',
                'Dental sealants (optional)'
            ]
        },
        
        'periodontal disease': {
            'severity': 'moderate',
            'doctor_urgency': 'Schedule appointment within 1 week',
            'description': 'Gum disease (periodontal disease) is inflammation and infection of the gums and bone supporting teeth.',
            'immediate_actions': [
                'Brush gently but thoroughly twice daily',
                'Floss carefully once daily',
                'Rinse with antiseptic mouthwash',
                'Avoid smoking/tobacco',
                'Eat anti-inflammatory foods'
            ],
            'home_remedies': [
                'Warm salt water rinses (reduces inflammation)',
                'Oil pulling with coconut oil',
                'Hydrogen peroxide rinse (diluted)',
                'Green tea (anti-inflammatory)',
                'Vitamin C rich foods',
                'Turmeric paste application'
            ],
            'when_to_see_doctor': [
                'See dentist within 1 week',
                'Professional cleaning and scaling needed',
                'May require deep cleaning (scaling and root planing)',
                'Immediate if pus, severe pain, or loose teeth'
            ],
            'prevention': [
                'Excellent oral hygiene',
                'Professional cleanings every 3-6 months',
                'Don\'t smoke',
                'Control diabetes (if applicable)',
                'Healthy diet',
                'Manage stress'
            ],
            'treatment_options': [
                'Deep cleaning (scaling and root planing)',
                'Antibiotics',
                'Antimicrobial mouth rinse',
                'Surgery (advanced cases)',
                'Laser therapy',
                'Bone/tissue grafts (severe cases)'
            ]
        },
        
        'tooth fracture': {
            'severity': 'moderate-high',
            'doctor_urgency': 'Schedule emergency dental appointment today',
            'description': 'A fractured tooth is a crack or break in the tooth structure - needs prompt attention.',
            'immediate_actions': [
                '⚠️ Call dentist for emergency appointment',
                'Rinse mouth with warm water',
                'Apply cold compress to reduce swelling',
                'Save any broken pieces',
                'Take pain reliever if needed',
                'Avoid chewing on that side'
            ],
            'home_remedies': [
                'Rinse with warm salt water',
                'Cold compress on cheek (15 min on, 15 min off)',
                'Temporary dental cement from pharmacy (if available)',
                'Soft diet only',
                'Avoid temperature extremes',
                'Clove oil for pain'
            ],
            'when_to_see_doctor': [
                '⚠️ Emergency dental visit needed today or tomorrow',
                'Fractures can lead to infection',
                'Nerve may be exposed (severe pain)',
                'Don\'t delay - complications worsen quickly'
            ],
            'prevention': [
                'Wear mouthguard for sports',
                'Don\'t chew ice or hard objects',
                'Address teeth grinding (bruxism)',
                'Treat cavities promptly',
                'Avoid using teeth as tools'
            ],
            'treatment_options': [
                'Dental bonding (minor chips)',
                'Crown (moderate fractures)',
                'Root canal + crown (nerve exposure)',
                'Veneer (front tooth)',
                'Extraction (severe, non-restorable)'
            ]
        },
        
        'dental calculus': {
            'severity': 'low-moderate',
            'doctor_urgency': 'Schedule cleaning appointment within 2-4 weeks',
            'description': 'Dental calculus (tartar) is hardened plaque that can only be removed by a dentist.',
            'immediate_actions': [
                'Improve brushing technique',
                'Increase flossing frequency',
                'Use tartar-control toothpaste',
                'Rinse with antiseptic mouthwash',
                'Schedule professional cleaning'
            ],
            'home_remedies': [
                'Brush twice daily (2 minutes each)',
                'Baking soda rinse (1 tsp in water)',
                'White vinegar diluted rinse (small amount)',
                'Eat fibrous fruits/vegetables',
                'Oil pulling',
                'Note: Home remedies cannot remove existing calculus'
            ],
            'when_to_see_doctor': [
                'Schedule professional dental cleaning',
                'Tartar cannot be removed at home',
                'Professional scaling required',
                'May need deep cleaning if under gums'
            ],
            'prevention': [
                'Brush twice daily properly',
                'Floss daily',
                'Use tartar-control toothpaste',
                'Antiseptic mouthwash',
                'Professional cleanings every 6 months',
                'Limit sugary/acidic foods'
            ],
            'treatment_options': [
                'Professional dental cleaning (scaling)',
                'Ultrasonic cleaning',
                'Polishing',
                'Fluoride treatment',
                'Deep scaling (if subgingival)'
            ]
        }
    }
    
    @staticmethod
    def get_skin_recommendation(condition: str, confidence: float) -> Dict:
        """
        Get comprehensive recommendation for skin condition.
        
        Args:
            condition: Detected skin condition
            confidence: Model confidence (0-1)
            
        Returns:
            Dictionary with recommendations
        """
        condition_lower = condition.lower()
        
        # Find matching recommendation
        recommendation = None
        for key in MedicalRecommendations.SKIN_RECOMMENDATIONS.keys():
            if key in condition_lower or condition_lower in key:
                recommendation = MedicalRecommendations.SKIN_RECOMMENDATIONS[key].copy()
                break
        
        # Default if no match
        if not recommendation:
            recommendation = {
                'severity': 'unknown',
                'doctor_urgency': 'Consult dermatologist for proper evaluation',
                'description': 'Please see a dermatologist for accurate diagnosis.',
                'immediate_actions': ['Schedule dermatologist appointment', 'Document with photos'],
                'home_remedies': ['Gentle skincare', 'Sun protection'],
                'when_to_see_doctor': ['Schedule consultation with dermatologist'],
                'prevention': ['Regular skin checks', 'Sun protection'],
                'treatment_options': ['Consult dermatologist for options']
            }
        
        # Add confidence note
        if confidence < 0.7:
            recommendation['confidence_note'] = f"⚠️ Lower confidence ({confidence:.1%}) - dermatologist confirmation recommended"
        
        recommendation['detected_condition'] = condition
        recommendation['confidence'] = confidence
        
        return recommendation
    
    @staticmethod
    def get_dental_recommendation(condition: str, confidence: float) -> Dict:
        """
        Get comprehensive recommendation for dental condition.
        
        Args:
            condition: Detected dental condition
            confidence: Model confidence (0-1)
            
        Returns:
            Dictionary with recommendations
        """
        condition_lower = condition.lower()
        
        # Find matching recommendation
        recommendation = None
        for key in MedicalRecommendations.DENTAL_RECOMMENDATIONS.keys():
            if key in condition_lower or condition_lower in key:
                recommendation = MedicalRecommendations.DENTAL_RECOMMENDATIONS[key].copy()
                break
        
        # Default if no match
        if not recommendation:
            recommendation = {
                'severity': 'unknown',
                'doctor_urgency': 'Schedule dental appointment for evaluation',
                'description': 'Please see a dentist for accurate diagnosis.',
                'immediate_actions': ['Schedule dental appointment', 'Maintain good oral hygiene'],
                'home_remedies': ['Gentle brushing', 'Salt water rinse'],
                'when_to_see_doctor': ['Schedule consultation with dentist'],
                'prevention': ['Brush twice daily', 'Floss daily', 'Regular check-ups'],
                'treatment_options': ['Consult dentist for options']
            }
        
        # Add confidence note
        if confidence < 0.7:
            recommendation['confidence_note'] = f"⚠️ Lower confidence ({confidence:.1%}) - dentist confirmation recommended"
        
        recommendation['detected_condition'] = condition
        recommendation['confidence'] = confidence
        
        return recommendation


# Convenience functions
def get_skin_advice(condition: str, confidence: float) -> Dict:
    """Get skin condition recommendations."""
    return MedicalRecommendations.get_skin_recommendation(condition, confidence)


def get_dental_advice(condition: str, confidence: float) -> Dict:
    """Get dental condition recommendations."""
    return MedicalRecommendations.get_dental_recommendation(condition, confidence)

