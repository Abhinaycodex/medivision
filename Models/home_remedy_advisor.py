"""
MediVision Home Remedy Advisor - Gemini AI Powered
===================================================

Evidence-based home remedies and natural care recommendations using Google's Gemini AI.
Provides safe, practical home care solutions for various health conditions.

Author: MediVision Team
Date: November 2025
"""

import json
import logging
from typing import Dict
from gemini_service import GeminiService

logger = logging.getLogger(__name__)


class HomeRemedyAdvisor:
    """
    AI-powered home remedy recommendation system using Gemini.
    """
    
    def __init__(self):
        """Initialize Gemini service."""
        self.gemini = GeminiService()
    
    def get_home_remedies(self, condition: str, severity: str = 'moderate') -> Dict:
        """
        Generate evidence-based home remedies using Gemini AI.
        
        Args:
            condition: The health condition
            severity: Severity level (mild, moderate, severe)
            
        Returns:
            Dictionary with home remedy recommendations
        """
        try:
            # Create detailed prompt for Gemini
            prompt = f"""
You are a holistic health expert with knowledge of evidence-based home remedies, Ayurveda, and natural healing. Provide safe, practical home care recommendations.

**Condition**: {condition}
**Severity**: {severity}

Provide comprehensive home remedy guidance in JSON format:

{{
    "condition": "{condition}",
    "severity": "{severity}",
    "disclaimer": "Important safety disclaimer",
    "when_to_see_doctor": "Clear guidance on when professional care is needed",
    "immediate_relief": [
        {{
            "remedy": "Remedy name",
            "how_to": "Step-by-step instructions",
            "why_it_works": "Scientific/traditional explanation",
            "frequency": "How often to apply"
        }}
        // Include 3-5 immediate relief options
    ],
    "ayurvedic_remedies": [
        {{
            "remedy": "Ayurvedic remedy name",
            "ingredients": ["Ingredient 1", "Ingredient 2"],
            "preparation": "How to prepare",
            "usage": "How to use",
            "benefits": "Why it helps"
        }}
        // Include 3-4 Ayurvedic options
    ],
    "natural_remedies": [
        {{
            "remedy": "Natural remedy",
            "ingredients": "What you need",
            "method": "How to apply",
            "frequency": "How often",
            "evidence": "Scientific basis or traditional use"
        }}
        // Include 4-6 natural remedies
    ],
    "lifestyle_modifications": [
        "Modification 1",
        "Modification 2",
        "Modification 3"
    ],
    "dos": [
        "Do this 1",
        "Do this 2",
        "Do this 3"
    ],
    "donts": [
        "Don't do this 1",
        "Don't do this 2",
        "Don't do this 3"
    ],
    "prevention_tips": [
        "Prevention tip 1",
        "Prevention tip 2",
        "Prevention tip 3"
    ],
    "dietary_suggestions": [
        "Dietary suggestion 1",
        "Dietary suggestion 2"
    ],
    "expected_timeline": "When to expect improvement",
    "red_flags": [
        "Warning sign 1",
        "Warning sign 2"
    ]
}}

Focus on:
- Evidence-based remedies with scientific backing
- Traditional Ayurvedic wisdom
- Safety first - clear warnings
- Practical, accessible ingredients
- Step-by-step instructions
- When to seek professional help

IMPORTANT: Return ONLY valid JSON, no markdown or extra text.
"""
            
            logger.info(f"Generating home remedies for: {condition}")
            
            # Get response from Gemini
            response_text = self.gemini.generate_json_response(prompt)
            
            # Parse JSON response
            try:
                remedies = json.loads(response_text)
            except json.JSONDecodeError:
                # Try to extract JSON
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    remedies = json.loads(json_match.group())
                else:
                    raise ValueError("Could not parse JSON from Gemini response")
            
            logger.info("Home remedies generated successfully")
            return remedies
            
        except Exception as e:
            logger.error(f"Error generating home remedies: {e}")
            # Return fallback response
            return {
                'condition': condition,
                'severity': severity,
                'disclaimer': '⚠️ These are general suggestions. Always consult a healthcare professional for proper diagnosis and treatment.',
                'when_to_see_doctor': 'If symptoms worsen, persist beyond a few days, or you experience severe pain, bleeding, or fever, seek immediate medical attention.',
                'immediate_relief': [
                    {
                        'remedy': 'Cold/Warm Compress',
                        'how_to': 'Apply a clean cloth soaked in cold or warm water to the affected area for 10-15 minutes',
                        'why_it_works': 'Helps reduce inflammation and provides comfort',
                        'frequency': 'Every 2-3 hours as needed'
                    },
                    {
                        'remedy': 'Salt Water Rinse',
                        'how_to': 'Mix 1 teaspoon of salt in warm water and rinse gently',
                        'why_it_works': 'Natural antiseptic that reduces bacteria',
                        'frequency': '2-3 times daily'
                    }
                ],
                'ayurvedic_remedies': [
                    {
                        'remedy': 'Turmeric Paste',
                        'ingredients': ['Turmeric powder', 'Water or honey'],
                        'preparation': 'Mix turmeric with water to form a paste',
                        'usage': 'Apply to affected area',
                        'benefits': 'Anti-inflammatory and antimicrobial properties'
                    }
                ],
                'natural_remedies': [
                    {
                        'remedy': 'Proper Hygiene',
                        'ingredients': 'Clean water, gentle soap',
                        'method': 'Keep the affected area clean and dry',
                        'frequency': 'Daily',
                        'evidence': 'Prevents infection and promotes healing'
                    }
                ],
                'lifestyle_modifications': [
                    'Get adequate rest',
                    'Stay hydrated',
                    'Avoid irritants'
                ],
                'dos': [
                    'Maintain good hygiene',
                    'Follow a healthy diet',
                    'Get enough sleep'
                ],
                'donts': [
                    'Don\'t ignore worsening symptoms',
                    'Don\'t self-medicate without guidance',
                    'Don\'t delay professional care if needed'
                ],
                'prevention_tips': [
                    'Practice good hygiene',
                    'Maintain a healthy lifestyle',
                    'Regular health check-ups'
                ],
                'dietary_suggestions': [
                    'Eat a balanced diet rich in vitamins and minerals',
                    'Stay well-hydrated'
                ],
                'expected_timeline': 'Mild symptoms may improve in 3-7 days with proper care',
                'red_flags': [
                    'Severe or worsening pain',
                    'High fever',
                    'Signs of infection (pus, excessive swelling)',
                    'Difficulty breathing or swallowing'
                ],
                'error': str(e)
            }


def get_home_remedy_advisor():
    """Factory function to create HomeRemedyAdvisor instance."""
    return HomeRemedyAdvisor()
