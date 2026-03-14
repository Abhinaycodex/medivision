"""
MediVision AI Symptom Checker
==============================

Advanced natural language processing for symptom analysis and health assessment.
Provides intelligent symptom interpretation, risk assessment, and recommendations.

Features:
- Natural language symptom parsing
- Multi-symptom correlation analysis
- Severity scoring
- Triage recommendations
- Related condition suggestions

Author: MediVision Team
Date: November 2025
"""

import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import json
from gemini_service import GeminiService


class AISymptomChecker:
    """
    Intelligent symptom analysis system using Gemini AI and medical knowledge base.
    """
    
    def __init__(self):
        """Initialize symptom checker."""
        self.symptom_history = []
        try:
            self.gemini = GeminiService()
        except Exception as e:
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Failed to initialize Gemini service: {e}")
            self.gemini = None
    
    def analyze_symptoms(self, symptom_text: str, context: str = 'dental') -> Dict:
        """
        Analyze symptoms from natural language input using Gemini API.
        
        Args:
            symptom_text: User's description of symptoms
            context: 'dental' or 'skin'
            
        Returns:
            Comprehensive symptom analysis
        """
        # Prompt for Gemini
        prompt = f"""
Analyze the following {context} symptoms provided by a patient: "{symptom_text}"

Act as a medical AI assistant. Provide a detailed analysis in JSON format with the following structure:
{{
    "detected_symptoms": [
        {{"symptom": "symptom name", "severity_multiplier": 1.5, "keyword_matched": "word"}}
    ],
    "severity_score": 5.0,
    "urgency": {{
        "level": "routine",
        "action": "Consult a healthcare professional",
        "timeframe": "Within a week",
        "color": "#10b981"
    }},
    "related_conditions": ["condition1", "condition2"],
    "insights": ["insight1", "insight2"],
    "follow_up_questions": ["question1", "question2"],
    "self_care_recommendations": ["rec1", "rec2"],
    "potential_conditions": ["potential1", "potential2"],
    "red_flags": [
        {{"flag": "symptom", "explanation": "why it is concerning", "urgency": "high"}}
    ],
    "recommendation": ["step1", "step2"]
}}

Base the urgency on medical guidelines. If unsure, err on the side of caution.

IMPORTANT: Respond with valid JSON only. Do not use markdown code blocks or extra text.
"""
        
        import logging
        logger = logging.getLogger('ai_symptom_checker')
        logger.setLevel(logging.INFO)
        
        # Check if Gemini is available
        if not self.gemini:
            logger.warning("Gemini service not available, using rule-based analysis")
            print("WARNING: Gemini service not available")
            return self._analyze_symptoms_rule_based(symptom_text, context)
        
        try:
            # Call Gemini API
            logger.info(f"Calling Gemini API for symptom analysis...")
            print("DEBUG: Calling Gemini API for symptom analysis")
            
            response_text = self.gemini.generate_json_response(prompt)
            logger.info(f"Gemini response length: {len(response_text)}")
            print(f"DEBUG: Got response of length {len(response_text)}")
            
            # Check if response is empty
            if not response_text or response_text.strip() == "{}":
                logger.error(f"Empty response from Gemini: '{response_text}'")
                raise ValueError("Empty response from Gemini API")
            
            result = json.loads(response_text)
            logger.info(f"Successfully parsed Gemini response")
            
            # Add metadata
            result['analysis_timestamp'] = datetime.now().isoformat()
            result['input_text'] = symptom_text
            result['context'] = context
            result['symptom_count'] = len(result.get('detected_symptoms', []))
            
            # Ensure backward compatibility fields if missing
            if 'potential_conditions' not in result:
                result['potential_conditions'] = result.get('related_conditions', [])
            if 'recommendation' not in result:
                result['recommendation'] = result.get('self_care_recommendations', [])
                
            return result
            
        except Exception as e:
            # Fallback to legacy rule-based system if API fails
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Gemini API failed, falling back to rule-based analysis: {e}")
            return self._analyze_symptoms_rule_based(symptom_text, context)

    def _analyze_symptoms_rule_based(self, symptom_text: str, context: str = 'dental') -> Dict:
        """Legacy rule-based analysis (kept as fallback)."""
        symptom_text = symptom_text.lower()
        
        # Choose appropriate knowledge base
        symptoms_db = self.DENTAL_SYMPTOMS if context == 'dental' else self.SKIN_SYMPTOMS
        
        # Extract symptoms
        detected_symptoms = []
        severity_score = 0.0
        related_conditions = set()
        follow_up_questions = []
        
        for symptom_name, symptom_data in symptoms_db.items():
            # Check if any keyword matches
            for keyword in symptom_data['keywords']:
                if keyword in symptom_text:
                    detected_symptoms.append({
                        'symptom': symptom_name,
                        'keyword_matched': keyword,
                        'severity_multiplier': symptom_data['severity_multiplier']
                    })
                    severity_score += symptom_data['severity_multiplier']
                    related_conditions.update(symptom_data['related_conditions'])
                    follow_up_questions.extend(symptom_data['questions'][:2])  # Top 2 questions
                    break
        
        # Adjust severity based on duration and intensity keywords
        severity_score = self._adjust_severity(symptom_text, severity_score)
        
        # Determine urgency
        urgency = self._determine_urgency(severity_score)
        
        # Generate insights
        insights = self._generate_insights(detected_symptoms, related_conditions, context)
        
        # Self-care recommendations
        self_care = self._generate_self_care(detected_symptoms, context)
        
        # Red flags
        red_flags = self._check_red_flags(symptom_text, context)
        
        return {
            'analysis_timestamp': datetime.now().isoformat(),
            'input_text': symptom_text,
            'context': context,
            'detected_symptoms': detected_symptoms,
            'symptom_count': len(detected_symptoms),
            'severity_score': round(severity_score, 2),
            'urgency': urgency,
            'related_conditions': sorted(list(related_conditions)),
            'potential_conditions': sorted(list(related_conditions)), # Added for frontend compatibility
            'insights': insights,
            'follow_up_questions': follow_up_questions[:5],  # Top 5 questions
            'self_care_recommendations': self_care,
            'red_flags': red_flags,
            'recommendation': self._generate_next_steps(urgency, red_flags), # Renamed from next_steps for consistency
            'next_steps': self._generate_next_steps(urgency, red_flags)
        }
    
    # Dental symptoms knowledge base
    DENTAL_SYMPTOMS = {
        'pain': {
            'keywords': ['pain', 'hurt', 'ache', 'sore', 'painful', 'throbbing', 'sharp', 'dull'],
            'severity_multiplier': 1.5,
            'related_conditions': ['caries', 'cavity', 'abscess', 'periodontal disease', 'fracture'],
            'questions': [
                'Is the pain constant or intermittent?',
                'Does it hurt when eating hot/cold foods?',
                'Can you point to the exact tooth?'
            ]
        },
        'swelling': {
            'keywords': ['swollen', 'swelling', 'puffy', 'enlarged', 'inflamed'],
            'severity_multiplier': 2.0,
            'related_conditions': ['abscess', 'infection', 'periodontal disease'],
            'questions': [
                'How long has the swelling been present?',
                'Is there any discharge or pus?',
                'Do you have a fever?'
            ]
        },
        'bleeding': {
            'keywords': ['bleeding', 'blood', 'hemorrhage', 'red', 'bloody'],
            'severity_multiplier': 1.8,
            'related_conditions': ['periodontal disease', 'gingivitis', 'injury'],
            'questions': [
                'Does bleeding occur during brushing?',
                'Is the bleeding spontaneous?',
                'How much blood have you noticed?'
            ]
        },
        'sensitivity': {
            'keywords': ['sensitive', 'sensitivity', 'sensitive to', 'tingles'],
            'severity_multiplier': 1.2,
            'related_conditions': ['exposed dentin', 'cavity', 'enamel erosion', 'receding gums'],
            'questions': [
                'When did the sensitivity start?',
                'What triggers it (hot, cold, sweet)?',
                'Is it affecting multiple teeth?'
            ]
        },
        'discoloration': {
            'keywords': ['discolored', 'stained', 'dark', 'black', 'brown', 'yellow', 'white spot'],
            'severity_multiplier': 1.3,
            'related_conditions': ['caries', 'dead tooth', 'staining', 'fluorosis'],
            'questions': [
                'When did you first notice the discoloration?',
                'Is it on one tooth or multiple?',
                'Has the color changed over time?'
            ]
        },
        'loose_tooth': {
            'keywords': ['loose', 'wobbly', 'mobile', 'moving', 'shifting'],
            'severity_multiplier': 2.2,
            'related_conditions': ['advanced periodontal disease', 'trauma', 'bone loss'],
            'questions': [
                'How loose is the tooth?',
                'Was there any injury or trauma?',
                'Are other teeth loose too?'
            ]
        },
        'bad_breath': {
            'keywords': ['bad breath', 'halitosis', 'smell', 'odor', 'stink'],
            'severity_multiplier': 1.1,
            'related_conditions': ['periodontal disease', 'cavity', 'poor hygiene', 'infection'],
            'questions': [
                'How long have you had bad breath?',
                'Does it persist after brushing?',
                'Any unusual taste in mouth?'
            ]
        },
        'jaw_pain': {
            'keywords': ['jaw', 'tmj', 'clicking', 'popping', 'locked', 'joint'],
            'severity_multiplier': 1.4,
            'related_conditions': ['TMJ disorder', 'bruxism', 'arthritis'],
            'questions': [
                'Does your jaw click or pop?',
                'Difficulty opening/closing mouth?',
                'Do you grind your teeth at night?'
            ]
        }
    }
    
    # Skin symptoms knowledge base
    SKIN_SYMPTOMS = {
        'mole_changes': {
            'keywords': ['mole', 'changing', 'growing', 'irregular', 'asymmetric', 'border'],
            'severity_multiplier': 2.5,
            'related_conditions': ['melanoma', 'atypical nevus', 'dysplastic nevus'],
            'questions': [
                'Has the mole changed in size, shape, or color?',
                'Is the border irregular or blurred?',
                'Is it larger than a pencil eraser?'
            ]
        },
        'itching': {
            'keywords': ['itchy', 'itching', 'scratch', 'irritated'],
            'severity_multiplier': 1.2,
            'related_conditions': ['dermatitis', 'eczema', 'allergic reaction'],
            'questions': [
                'How long have you been itching?',
                'Any new products or exposures?',
                'Is there a rash?'
            ]
        },
        'lesion_bleeding': {
            'keywords': ['bleeding', 'blood', 'won\'t heal', 'non-healing', 'crusty'],
            'severity_multiplier': 2.3,
            'related_conditions': ['basal cell carcinoma', 'squamous cell carcinoma', 'infection'],
            'questions': [
                'How long has the lesion been present?',
                'Does it bleed easily when touched?',
                'Has it grown in size?'
            ]
        },
        'sun_damage': {
            'keywords': ['sun', 'sunburn', 'outdoor', 'tan', 'peeling'],
            'severity_multiplier': 1.6,
            'related_conditions': ['actinic keratosis', 'sun damage', 'photoaging'],
            'questions': [
                'Do you spend a lot of time outdoors?',
                'Do you use sunscreen regularly?',
                'Have you had severe sunburns?'
            ]
        }
    }
    
    # Urgency levels
    URGENCY_LEVELS = {
        'emergency': {
            'score_threshold': 8.0,
            'action': 'Seek emergency care immediately',
            'timeframe': 'Within hours',
            'color': '#dc2626'
        },
        'urgent': {
            'score_threshold': 6.0,
            'action': 'Schedule appointment within 24-48 hours',
            'timeframe': '1-2 days',
            'color': '#ea580c'
        },
        'soon': {
            'score_threshold': 4.0,
            'action': 'Schedule appointment within 1 week',
            'timeframe': '3-7 days',
            'color': '#f59e0b'
        },
        'routine': {
            'score_threshold': 2.0,
            'action': 'Schedule routine appointment',
            'timeframe': '2-4 weeks',
            'color': '#3b82f6'
        },
        'monitoring': {
            'score_threshold': 0,
            'action': 'Monitor and maintain good care',
            'timeframe': 'Ongoing',
            'color': '#10b981'
        }
    }
    
    def analyze_symptoms_legacy(self, symptom_text: str, context: str = 'dental') -> Dict:
        """
        Analyze symptoms from natural language input.
        
        Args:
            symptom_text: User's description of symptoms
            context: 'dental' or 'skin'
            
        Returns:
            Comprehensive symptom analysis
        """
        symptom_text = symptom_text.lower()
        
        # Choose appropriate knowledge base
        symptoms_db = self.DENTAL_SYMPTOMS if context == 'dental' else self.SKIN_SYMPTOMS
        
        # Extract symptoms
        detected_symptoms = []
        severity_score = 0.0
        related_conditions = set()
        follow_up_questions = []
        
        for symptom_name, symptom_data in symptoms_db.items():
            # Check if any keyword matches
            for keyword in symptom_data['keywords']:
                if keyword in symptom_text:
                    detected_symptoms.append({
                        'symptom': symptom_name,
                        'keyword_matched': keyword,
                        'severity_multiplier': symptom_data['severity_multiplier']
                    })
                    severity_score += symptom_data['severity_multiplier']
                    related_conditions.update(symptom_data['related_conditions'])
                    follow_up_questions.extend(symptom_data['questions'][:2])  # Top 2 questions
                    break
        
        # Adjust severity based on duration and intensity keywords
        severity_score = self._adjust_severity(symptom_text, severity_score)
        
        # Determine urgency
        urgency = self._determine_urgency(severity_score)
        
        # Generate insights
        insights = self._generate_insights(detected_symptoms, related_conditions, context)
        
        # Self-care recommendations
        self_care = self._generate_self_care(detected_symptoms, context)
        
        # Red flags
        red_flags = self._check_red_flags(symptom_text, context)
        
        return {
            'analysis_timestamp': datetime.now().isoformat(),
            'input_text': symptom_text,
            'context': context,
            'detected_symptoms': detected_symptoms,
            'symptom_count': len(detected_symptoms),
            'severity_score': round(severity_score, 2),
            'urgency': urgency,
            'related_conditions': sorted(list(related_conditions)),
            'insights': insights,
            'follow_up_questions': follow_up_questions[:5],  # Top 5 questions
            'self_care_recommendations': self_care,
            'red_flags': red_flags,
            'next_steps': self._generate_next_steps(urgency, red_flags)
        }
    
    def _adjust_severity(self, text: str, base_score: float) -> float:
        """Adjust severity based on intensity and duration keywords."""
        multiplier = 1.0
        
        # Duration adjustments
        if any(word in text for word in ['weeks', 'months', 'chronic', 'long time']):
            multiplier *= 1.3
        elif any(word in text for word in ['sudden', 'today', 'yesterday', 'acute']):
            multiplier *= 1.4
        
        # Intensity adjustments
        if any(word in text for word in ['severe', 'extreme', 'unbearable', 'worst', 'intense']):
            multiplier *= 1.8
        elif any(word in text for word in ['moderate', 'bad', 'strong']):
            multiplier *= 1.3
        elif any(word in text for word in ['mild', 'slight', 'minor']):
            multiplier *= 0.8
        
        # Emergency keywords
        if any(word in text for word in ['emergency', 'can\'t', 'cannot', 'unable', 'fever', 'pus', 'swelling']):
            multiplier *= 1.5
        
        return base_score * multiplier
    
    def _determine_urgency(self, severity_score: float) -> Dict:
        """Determine urgency level based on severity score."""
        for level_name, level_data in self.URGENCY_LEVELS.items():
            if severity_score >= level_data['score_threshold']:
                return {
                    'level': level_name,
                    'score': severity_score,
                    'action': level_data['action'],
                    'timeframe': level_data['timeframe'],
                    'color': level_data['color']
                }
        
        return self.URGENCY_LEVELS['monitoring']
    
    def _generate_insights(self, symptoms: List[Dict], conditions: set, context: str) -> List[str]:
        """Generate intelligent insights from symptom analysis."""
        insights = []
        
        if len(symptoms) == 0:
            insights.append("No specific symptoms detected. Consider describing your concerns in more detail.")
        elif len(symptoms) == 1:
            insights.append(f"Single symptom detected: {symptoms[0]['symptom']}. This may indicate early-stage issues.")
        else:
            insights.append(f"Multiple symptoms detected ({len(symptoms)}). Combined symptoms may indicate a more serious condition.")
        
        if len(conditions) > 0:
            insights.append(f"Your symptoms are commonly associated with: {', '.join(list(conditions)[:3])}")
        
        # Context-specific insights
        if context == 'dental':
            if any('pain' in s['symptom'] for s in symptoms) and any('swelling' in s['symptom'] for s in symptoms):
                insights.append("⚠️ Combined pain and swelling may indicate infection - seek dental care promptly.")
            if any('bleeding' in s['symptom'] for s in symptoms):
                insights.append("Gum bleeding often indicates periodontal issues - professional cleaning recommended.")
        else:  # skin
            if any('mole' in s['symptom'] for s in symptoms):
                insights.append("⚠️ Changes in moles should be evaluated by a dermatologist promptly.")
            if any('bleeding' in s['symptom'] for s in symptoms):
                insights.append("⚠️ Non-healing or bleeding lesions require professional evaluation to rule out skin cancer.")
        
        return insights
    
    def _generate_self_care(self, symptoms: List[Dict], context: str) -> List[str]:
        """Generate self-care recommendations."""
        self_care = []
        
        if context == 'dental':
            if any('pain' in s['symptom'] for s in symptoms):
                self_care.extend([
                    'Rinse with warm salt water (1 tsp salt in 8 oz water)',
                    'Take over-the-counter pain reliever (ibuprofen or acetaminophen)',
                    'Avoid very hot, cold, or sugary foods'
                ])
            if any('bleeding' in s['symptom'] for s in symptoms):
                self_care.extend([
                    'Brush gently with soft-bristled toothbrush',
                    'Floss daily using proper technique',
                    'Rinse with antiseptic mouthwash'
                ])
            if any('sensitivity' in s['symptom'] for s in symptoms):
                self_care.extend([
                    'Use toothpaste for sensitive teeth',
                    'Avoid acidic foods and drinks',
                    'Don\'t brush immediately after eating acidic foods'
                ])
        else:  # skin
            if any('itching' in s['symptom'] for s in symptoms):
                self_care.extend([
                    'Apply cool compress to affected area',
                    'Use fragrance-free moisturizer',
                    'Avoid scratching (can cause infection)'
                ])
            self_care.extend([
                'Protect from sun exposure',
                'Keep area clean and dry',
                'Monitor for any changes'
            ])
        
        # General recommendations
        self_care.extend([
            'Stay hydrated',
            'Get adequate rest',
            'Document symptoms with photos'
        ])
        
        return self_care[:6]  # Return top 6 recommendations
    
    def _check_red_flags(self, text: str, context: str) -> List[Dict]:
        """Check for emergency red flags."""
        red_flags = []
        
        emergency_keywords = {
            'dental': {
                'severe swelling': 'Can indicate serious infection',
                'difficulty swallowing': 'Possible airway compromise',
                'difficulty breathing': 'Emergency - seek immediate care',
                'high fever': 'Possible systemic infection',
                'pus': 'Active infection present',
                'trauma': 'Possible fracture or avulsion',
                'knocked out': 'Dental emergency - see dentist within 30 minutes'
            },
            'skin': {
                'rapid growth': 'Possible aggressive malignancy',
                'bleeding easily': 'Suspicious lesion characteristic',
                'won\'t heal': 'Classic cancer warning sign',
                'black': 'Possible melanoma',
                'changing mole': 'Melanoma warning sign',
                'multiple symptoms': 'Possible systemic condition'
            }
        }
        
        for keyword, explanation in emergency_keywords.get(context, {}).items():
            if keyword in text:
                red_flags.append({
                    'flag': keyword,
                    'explanation': explanation,
                    'urgency': 'high'
                })
        
        return red_flags
    
    def _generate_next_steps(self, urgency: Dict, red_flags: List[Dict]) -> List[str]:
        """Generate actionable next steps."""
        steps = []
        
        if red_flags:
            steps.append(f"⚠️ {len(red_flags)} red flag(s) detected - seek professional care immediately")
        
        steps.append(urgency['action'])
        steps.append('Take clear photos to show your doctor')
        steps.append('Keep a symptom diary noting changes')
        
        if urgency['level'] in ['emergency', 'urgent']:
            steps.append('Do not delay - schedule appointment today')
        else:
            steps.append('Follow self-care recommendations while awaiting appointment')
        
        return steps
    
    def symptom_timeline_analysis(self, symptoms_over_time: List[Dict]) -> Dict:
        """
        Analyze symptom progression over time.
        
        Args:
            symptoms_over_time: List of {timestamp, symptoms, severity} dicts
            
        Returns:
            Progression analysis
        """
        if len(symptoms_over_time) < 2:
            return {
                'status': 'insufficient_data',
                'message': 'Need at least 2 symptom reports to analyze progression'
            }
        
        # Sort by timestamp
        timeline = sorted(symptoms_over_time, key=lambda x: x['timestamp'])
        
        # Analyze trends
        severity_trend = []
        for entry in timeline:
            severity_trend.append(entry.get('severity', 0))
        
        # Calculate progression
        if severity_trend[-1] > severity_trend[0]:
            progression = 'worsening'
            concern = 'Symptoms appear to be worsening - consider scheduling appointment sooner'
        elif severity_trend[-1] < severity_trend[0]:
            progression = 'improving'
            concern = 'Symptoms showing improvement - continue current care'
        else:
            progression = 'stable'
            concern = 'Symptoms stable - continue monitoring'
        
        return {
            'status': 'analyzed',
            'timeline_entries': len(timeline),
            'first_report': timeline[0]['timestamp'],
            'latest_report': timeline[-1]['timestamp'],
            'progression': progression,
            'severity_trend': severity_trend,
            'assessment': concern,
            'recommendation': self._timeline_recommendation(progression, len(timeline))
        }
    
    def _timeline_recommendation(self, progression: str, num_entries: int) -> str:
        """Generate recommendation based on timeline analysis."""
        if progression == 'worsening' and num_entries >= 3:
            return '⚠️ Consistent worsening trend - seek professional evaluation soon'
        elif progression == 'improving':
            return '✓ Improvement noted - continue current treatment and monitoring'
        elif progression == 'stable' and num_entries >= 5:
            return 'Persistent symptoms - consider professional evaluation for underlying cause'
        else:
            return 'Continue monitoring and document any changes'


# Convenience function
def analyze_symptoms(text: str, context: str = 'dental') -> Dict:
    """Analyze symptoms from natural language."""
    checker = AISymptomChecker()
    return checker.analyze_symptoms(text, context)

