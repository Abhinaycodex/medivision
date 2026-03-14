"""
MediVision Nutrition Advisor - Gemini AI Powered
=================================================

Personalized nutrition recommendations using Google's Gemini AI.
Provides condition-specific dietary advice, meal plans, and nutritional guidance.

Author: MediVision Team
Date: November 2025
"""

import json
import logging
from typing import Dict
from gemini_service import GeminiService

logger = logging.getLogger(__name__)


class NutritionAdvisor:
    """
    AI-powered nutrition recommendation system using Gemini.
    """
    
    def __init__(self):
        """Initialize Gemini service."""
        self.gemini = GeminiService()
    
    def get_nutrition_plan(self, condition: str, condition_type: str = 'general') -> Dict:
        """
        Generate personalized nutrition plan using Gemini AI.
        
        Args:
            condition: The diagnosed health condition
            condition_type: Type of condition (dental, skin, hair, general)
            
        Returns:
            Dictionary with comprehensive nutrition plan
        """
        try:
            # Create detailed prompt for Gemini
            prompt = f"""
You are a professional nutritionist and dietitian. Create a comprehensive, personalized nutrition plan for a patient with the following condition:

**Condition**: {condition}
**Type**: {condition_type}

Provide a detailed nutrition plan in JSON format with the following structure:

{{
    "condition": "{condition}",
    "overview": "Brief explanation of how nutrition affects this condition",
    "foods_to_eat": [
        {{"food": "Food name", "benefit": "Why it helps", "frequency": "How often"}},
        // Include 8-10 foods
    ],
    "foods_to_avoid": [
        {{"food": "Food name", "reason": "Why to avoid"}},
        // Include 6-8 foods
    ],
    "key_nutrients": [
        {{"nutrient": "Nutrient name", "amount": "Daily amount", "sources": "Food sources"}},
        // Include 5-7 nutrients
    ],
    "meal_plan": {{
        "breakfast": ["Option 1", "Option 2", "Option 3"],
        "lunch": ["Option 1", "Option 2", "Option 3"],
        "dinner": ["Option 1", "Option 2", "Option 3"],
        "snacks": ["Option 1", "Option 2", "Option 3"]
    }},
    "supplements": ["Supplement 1", "Supplement 2", "Supplement 3"],
    "hydration": "Water intake recommendations",
    "lifestyle_tips": ["Tip 1", "Tip 2", "Tip 3"],
    "foods_for_healing": ["Food 1", "Food 2", "Food 3"],
    "timeline": "Expected timeline for nutritional benefits"
}}

Focus on:
- Evidence-based recommendations
- Practical, accessible foods (include Indian/local options where relevant)
- Clear explanations of benefits
- Realistic meal suggestions
- Safety considerations

IMPORTANT: Return ONLY valid JSON, no markdown formatting or extra text.
"""
            
            logger.info(f"Generating nutrition plan for: {condition}")
            
            # Get response from Gemini
            response_text = self.gemini.generate_json_response(prompt)
            
            # Parse JSON response
            try:
                nutrition_plan = json.loads(response_text)
            except json.JSONDecodeError:
                # If JSON parsing fails, try to extract JSON from response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    nutrition_plan = json.loads(json_match.group())
                else:
                    raise ValueError("Could not parse JSON from Gemini response")
            
            logger.info("Nutrition plan generated successfully")
            return nutrition_plan
            
        except Exception as e:
            logger.error(f"Error generating nutrition plan: {e}")
            # Return fallback response
            return {
                'condition': condition,
                'overview': f'Nutrition plays an important role in managing {condition}. Consult a nutritionist for personalized advice.',
                'foods_to_eat': [
                    {'food': 'Fresh fruits and vegetables', 'benefit': 'Rich in vitamins and antioxidants', 'frequency': 'Daily'},
                    {'food': 'Whole grains', 'benefit': 'Provide sustained energy and fiber', 'frequency': 'Daily'},
                    {'food': 'Lean proteins', 'benefit': 'Support tissue repair and healing', 'frequency': 'Daily'},
                    {'food': 'Nuts and seeds', 'benefit': 'Healthy fats and minerals', 'frequency': '3-4 times/week'},
                    {'food': 'Dairy or alternatives', 'benefit': 'Calcium and vitamin D', 'frequency': 'Daily'}
                ],
                'foods_to_avoid': [
                    {'food': 'Processed foods', 'reason': 'High in unhealthy additives'},
                    {'food': 'Excessive sugar', 'reason': 'Can worsen inflammation'},
                    {'food': 'Trans fats', 'reason': 'Harmful to overall health'}
                ],
                'key_nutrients': [
                    {'nutrient': 'Vitamin C', 'amount': '75-90mg/day', 'sources': 'Citrus fruits, berries'},
                    {'nutrient': 'Vitamin D', 'amount': '600-800 IU/day', 'sources': 'Sunlight, fatty fish'},
                    {'nutrient': 'Calcium', 'amount': '1000mg/day', 'sources': 'Dairy, leafy greens'}
                ],
                'meal_plan': {
                    'breakfast': ['Oatmeal with fruits', 'Whole grain toast with eggs', 'Yogurt with nuts'],
                    'lunch': ['Grilled chicken with vegetables', 'Fish with brown rice', 'Lentil soup with salad'],
                    'dinner': ['Vegetable curry with roti', 'Grilled fish with quinoa', 'Chicken stir-fry'],
                    'snacks': ['Fresh fruits', 'Nuts', 'Vegetable sticks with hummus']
                },
                'supplements': ['Consult healthcare provider for supplement recommendations'],
                'hydration': 'Drink 8-10 glasses of water daily',
                'lifestyle_tips': ['Eat regular meals', 'Avoid skipping breakfast', 'Practice portion control'],
                'foods_for_healing': ['Protein-rich foods', 'Vitamin C sources', 'Anti-inflammatory foods'],
                'timeline': 'Nutritional benefits typically appear within 2-4 weeks',
                'error': str(e)
            }


def get_nutrition_advisor():
    """Factory function to create NutritionAdvisor instance."""
    return NutritionAdvisor()
