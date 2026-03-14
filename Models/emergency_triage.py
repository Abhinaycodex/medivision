"""
MediVision Emergency Triage System
===================================

AI-powered emergency assessment to help users decide if they need immediate medical attention.
Based on symptoms, provides urgency classification and clear guidance.

Features:
- Emergency vs non-emergency classification
- Red flag symptom detection
- Time-to-treatment recommendations
- When to call ambulance guidance
- Nearest emergency facility suggestions

Author: MediVision Team
Date: November 2025
"""

from typing import Dict, List, Optional
import re


class EmergencyTriageSystem:
    """
    Intelligent emergency triage system for medical conditions.
    """
    
    # Red flag symptoms that require immediate emergency care
    RED_FLAG_SYMPTOMS = {
        'cardiac': [
            'chest pain',
            'chest pressure',
            'pain radiating to arm',
            'pain radiating to jaw',
            'shortness of breath',
            'severe sweating',
            'feeling of impending doom',
            'irregular heartbeat',
            'fainting',
            'loss of consciousness'
        ],
        'neurological': [
            'sudden severe headache',
            'worst headache of life',
            'confusion',
            'slurred speech',
            'facial drooping',
            'arm weakness',
            'leg weakness',
            'numbness',
            'vision changes',
            'double vision',
            'seizure',
            'loss of balance'
        ],
        'respiratory': [
            'difficulty breathing',
            'cannot speak full sentences',
            'blue lips',
            'blue fingernails',
            'choking',
            'severe wheezing',
            'gasping for air'
        ],
        'trauma': [
            'severe bleeding',
            'deep wound',
            'broken bone visible',
            'severe burn',
            'head injury with confusion',
            'spinal injury',
            'eye injury',
            'severe pain after fall'
        ],
        'abdominal': [
            'severe abdominal pain',
            'rigid abdomen',
            'vomiting blood',
            'blood in stool',
            'black tarry stool',
            'severe dehydration'
        ],
        'allergic': [
            'swelling of throat',
            'swelling of tongue',
            'difficulty swallowing',
            'hives with breathing difficulty',
            'severe allergic reaction'
        ],
        'mental_health': [
            'suicidal thoughts',
            'thoughts of harming self',
            'thoughts of harming others',
            'severe panic attack',
            'hallucinations',
            'severe agitation'
        ]
    }
    
    # Moderate urgency symptoms (seek care within hours)
    URGENT_SYMPTOMS = [
        'fever over 103°F',
        'fever over 39.4°C',
        'persistent vomiting',
        'severe diarrhea',
        'dehydration signs',
        'severe pain',
        'unable to urinate',
        'blood in urine',
        'severe rash',
        'severe headache',
        'persistent cough',
        'difficulty swallowing'
    ]
    
    def __init__(self):
        """Initialize triage system."""
        pass
    
    def assess_urgency(self,
                      symptoms: str,
                      age: int = None,
                      existing_conditions: List[str] = None,
                      duration: str = None) -> Dict:
        """
        Assess medical urgency based on symptoms.
        
        Args:
            symptoms: Description of symptoms
            age: Patient age (important for risk assessment)
            existing_conditions: List of pre-existing medical conditions
            duration: How long symptoms have been present
            
        Returns:
            Urgency assessment with recommendations
        """
        symptoms_lower = symptoms.lower()
        
        # Check for red flag symptoms
        red_flags = self._check_red_flags(symptoms_lower)
        
        # Check for urgent symptoms
        urgent_flags = self._check_urgent_symptoms(symptoms_lower)
        
        # Risk modifiers
        high_risk = self._assess_risk_factors(age, existing_conditions)
        
        # Determine urgency level
        if red_flags:
            urgency_level = 'EMERGENCY'
            color = 'red'
            action = 'Call ambulance (102/108) immediately or go to nearest ER'
            time_frame = 'NOW - Do not delay'
            severity_score = 10
        elif urgent_flags or (high_risk and len(symptoms_lower) > 50):
            urgency_level = 'URGENT'
            color = 'orange'
            action = 'Seek medical attention within 1-2 hours'
            time_frame = 'Within 1-2 hours'
            severity_score = 7
        elif high_risk:
            urgency_level = 'SEMI-URGENT'
            color = 'yellow'
            action = 'See doctor within 24 hours'
            time_frame = 'Within 24 hours'
            severity_score = 5
        else:
            urgency_level = 'ROUTINE'
            color = 'green'
            action = 'Schedule doctor appointment when convenient'
            time_frame = 'Within a few days'
            severity_score = 3
        
        # Generate specific guidance
        guidance = self._generate_guidance(urgency_level, red_flags, urgent_flags)
        
        # What to do while waiting
        immediate_actions = self._get_immediate_actions(urgency_level, symptoms_lower)
        
        # Emergency numbers
        emergency_contacts = self._get_emergency_contacts()
        
        return {
            'urgency_level': urgency_level,
            'severity_score': severity_score,
            'color_code': color,
            'action_required': action,
            'time_frame': time_frame,
            'red_flags_detected': red_flags,
            'urgent_symptoms_detected': urgent_flags,
            'high_risk_patient': high_risk,
            'guidance': guidance,
            'immediate_actions': immediate_actions,
            'emergency_contacts': emergency_contacts,
            'disclaimer': '⚠️ This is an AI assessment tool, not a substitute for professional medical judgment. When in doubt, seek immediate medical care.'
        }
    
    def _check_red_flags(self, symptoms: str) -> List[str]:
        """Check for red flag emergency symptoms."""
        detected = []
        
        for category, symptom_list in self.RED_FLAG_SYMPTOMS.items():
            for symptom in symptom_list:
                if symptom in symptoms:
                    detected.append({
                        'symptom': symptom,
                        'category': category,
                        'severity': 'CRITICAL'
                    })
        
        return detected
    
    def _check_urgent_symptoms(self, symptoms: str) -> List[str]:
        """Check for urgent (non-emergency) symptoms."""
        detected = []
        
        for symptom in self.URGENT_SYMPTOMS:
            if symptom in symptoms:
                detected.append(symptom)
        
        return detected
    
    def _assess_risk_factors(self, age: int, existing_conditions: List[str]) -> bool:
        """Assess if patient has high-risk factors."""
        high_risk = False
        
        # Age-based risk
        if age:
            if age < 2 or age > 65:
                high_risk = True
        
        # Condition-based risk
        high_risk_conditions = [
            'diabetes', 'heart disease', 'hypertension', 'copd',
            'asthma', 'immunocompromised', 'cancer', 'kidney disease',
            'liver disease', 'pregnant', 'pregnancy'
        ]
        
        if existing_conditions:
            for condition in existing_conditions:
                if any(risk in condition.lower() for risk in high_risk_conditions):
                    high_risk = True
                    break
        
        return high_risk
    
    def _generate_guidance(self, urgency_level: str, red_flags: List, urgent_flags: List) -> List[str]:
        """Generate specific guidance based on urgency."""
        guidance = []
        
        if urgency_level == 'EMERGENCY':
            guidance.append('🚨 This may be a medical emergency')
            guidance.append('Call ambulance: 102 (National) or 108 (State)')
            guidance.append('Do not drive yourself - get emergency transport')
            guidance.append('If alone, inform a neighbor or call someone immediately')
            guidance.append('Keep phone accessible to call for help')
            
            if any('cardiac' in str(rf.get('category', '')) for rf in red_flags):
                guidance.append('If heart attack suspected: Chew aspirin (if not allergic) and sit down')
            if any('neurological' in str(rf.get('category', '')) for rf in red_flags):
                guidance.append('If stroke suspected: Note time symptoms started (critical for treatment)')
        
        elif urgency_level == 'URGENT':
            guidance.append('⚠️ Seek medical attention soon')
            guidance.append('Go to nearest hospital emergency room')
            guidance.append('Or visit 24-hour urgent care clinic')
            guidance.append('Have someone drive you if possible')
            guidance.append('Bring list of current medications')
        
        elif urgency_level == 'SEMI-URGENT':
            guidance.append('⏰ See a doctor within 24 hours')
            guidance.append('Call your regular doctor for appointment')
            guidance.append('Or visit walk-in clinic')
            guidance.append('Monitor symptoms - if they worsen, seek care sooner')
        
        else:  # ROUTINE
            guidance.append('✅ Schedule routine doctor visit')
            guidance.append('Make appointment with your regular doctor')
            guidance.append('Prepare list of symptoms to discuss')
            guidance.append('Monitor and note any changes in symptoms')
        
        return guidance
    
    def _get_immediate_actions(self, urgency_level: str, symptoms: str) -> List[str]:
        """Get immediate actions while waiting for care."""
        actions = []
        
        if urgency_level == 'EMERGENCY':
            actions.append('Stay calm and sit or lie down')
            actions.append('Do not eat or drink anything')
            actions.append('Loosen tight clothing')
            actions.append('Stay with someone if possible')
        else:
            actions.append('Rest and avoid strenuous activity')
            actions.append('Stay hydrated with water')
            actions.append('Monitor and note your symptoms')
            
            if 'fever' in symptoms:
                actions.append('Take paracetamol (Crocin/Dolo 650mg) for fever')
            if 'pain' in symptoms:
                actions.append('Take paracetamol 500-650mg for pain (if safe for you)')
            if 'vomit' in symptoms or 'nausea' in symptoms:
                actions.append('Avoid solid foods, try clear liquids')
        
        return actions
    
    def _get_emergency_contacts(self) -> Dict:
        """Get relevant emergency contact numbers for India."""
        return {
            'ambulance': {
                'national': '102',
                'state': '108',
                'description': 'Emergency ambulance services'
            },
            'police': {
                'number': '100',
                'description': 'Police emergency'
            },
            'women_helpline': {
                'number': '1091',
                'description': 'Women in distress'
            },
            'disaster_management': {
                'number': '108',
                'description': 'Disaster management services'
            },
            'poison_control': {
                'number': 'Contact local hospital',
                'description': 'For poisoning cases'
            }
        }


# Convenience function
def assess_emergency(symptoms: str, **kwargs) -> Dict:
    """Quick emergency assessment."""
    triage = EmergencyTriageSystem()
    return triage.assess_urgency(symptoms, **kwargs)

