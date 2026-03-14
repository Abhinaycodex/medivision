"""
MediVision Medication Interaction Checker - Gemini AI Powered
==============================================================

Drug interaction analysis and medication safety checking using Google's Gemini AI.
Provides warnings, interaction details, and safety recommendations.

Author: MediVision Team
Date: November 2025
"""

import json
import logging
from typing import Dict, List
from gemini_service import GeminiService

logger = logging.getLogger(__name__)


class MedicationInteractionChecker:
    """
    AI-powered medication interaction checker using Gemini.
    """
    
    def __init__(self):
        """Initialize Gemini service."""
        self.gemini = GeminiService()
    
    def check_interactions(self, current_medications: List[str], proposed_treatment: str) -> Dict:
        """
        Check for drug interactions using Gemini AI.
        
        Args:
            current_medications: List of medications currently taking
            proposed_treatment: New medication or treatment being considered
            
        Returns:
            Dictionary with interaction analysis
        """
        try:
            # Format medications list
            meds_list = ", ".join(current_medications) if current_medications else "None"
            
            # Create detailed prompt for Gemini
            prompt = f"""
You are a clinical pharmacist with expertise in drug interactions. Analyze potential interactions between medications.

**Current Medications**: {meds_list}
**Proposed Treatment**: {proposed_treatment}

Provide a comprehensive medication interaction analysis in JSON format:

{{
    "safety_level": "safe" | "caution" | "warning" | "contraindicated",
    "safety_color": "green" | "yellow" | "orange" | "red",
    "overall_assessment": "Brief summary of interaction risk",
    "interactions": [
        {{
            "drug1": "Medication name",
            "drug2": "Medication name",
            "severity": "minor" | "moderate" | "major",
            "description": "What happens when combined",
            "mechanism": "How the interaction occurs",
            "management": "How to manage this interaction"
        }}
        // List all significant interactions
    ],
    "warnings": [
        "Warning 1",
        "Warning 2"
    ],
    "recommendations": [
        "Recommendation 1",
        "Recommendation 2",
        "Recommendation 3"
    ],
    "monitoring_needed": [
        "What to monitor 1",
        "What to monitor 2"
    ],
    "timing_advice": "Advice on when to take medications",
    "food_interactions": "Any food/drink to avoid",
    "alternative_options": ["Alternative 1", "Alternative 2"],
    "consult_required": true/false,
    "emergency_signs": ["Sign 1", "Sign 2"]
}}

Consider:
- Drug-drug interactions
- Severity levels
- Clinical significance
- Practical management strategies
- Patient safety

If no current medications: analyze the proposed treatment for general safety considerations, side effects, and precautions.

IMPORTANT: Return ONLY valid JSON, no markdown or extra text.
"""
            
            logger.info(f"Checking interactions for: {proposed_treatment}")
            
            # Get response from Gemini
            response_text = self.gemini.generate_json_response(prompt)
            
            # Parse JSON response
            try:
                interaction_check = json.loads(response_text)
            except json.JSONDecodeError:
                # Try to extract JSON
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    interaction_check = json.loads(json_match.group())
                else:
                    raise ValueError("Could not parse JSON from Gemini response")
            
            logger.info("Medication interaction check completed")
            return interaction_check
            
        except Exception as e:
            logger.error(f"Error checking medication interactions: {e}")
            # Return fallback response
            return {
                'safety_level': 'caution',
                'safety_color': 'yellow',
                'overall_assessment': f'Unable to complete full interaction analysis. Please consult a pharmacist or healthcare provider about combining {proposed_treatment} with your current medications.',
                'interactions': [],
                'warnings': [
                    'Always inform your healthcare provider about all medications you are taking',
                    'Include over-the-counter drugs, supplements, and herbal products',
                    'Never stop or start medications without medical advice'
                ],
                'recommendations': [
                    'Consult your doctor or pharmacist before starting this treatment',
                    'Keep an updated list of all your medications',
                    'Report any unusual symptoms immediately'
                ],
                'monitoring_needed': [
                    'Watch for unusual side effects',
                    'Monitor your overall health status'
                ],
                'timing_advice': 'Follow your healthcare provider\'s instructions',
                'food_interactions': 'Ask your pharmacist about food interactions',
                'alternative_options': ['Discuss alternatives with your healthcare provider'],
                'consult_required': True,
                'emergency_signs': [
                    'Severe allergic reaction (difficulty breathing, swelling)',
                    'Chest pain or irregular heartbeat',
                    'Severe dizziness or fainting',
                    'Unusual bleeding or bruising'
                ],
                'error': str(e)
            }


def get_medication_checker():
    """Factory function to create MedicationInteractionChecker instance."""
    return MedicationInteractionChecker()
