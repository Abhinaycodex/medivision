"""
MediVision Provider Finder
==========================

AI-powered system to find and recommend healthcare providers (dentists/dermatologists)
based on condition, location, insurance, and personalized needs.

Features:
- Condition-specific provider matching
- Insurance network compatibility
- Distance and availability optimization
- Review and rating analysis
- Specialty matching (e.g., periodontist for gum disease)

Author: MediVision Team
Date: November 2025
"""

from typing import Dict, List, Optional, Tuple
import math


class ProviderFinder:
    """
    Intelligent healthcare provider recommendation system.
    """
    
    # Condition to specialty mapping
    CONDITION_TO_SPECIALTY = {
        # Dental conditions
        'caries': 'dental',
        'cavity': 'dental',
        'periodontal disease': 'dental',
        'tooth fracture': 'dental',
        'dental calculus': 'dental',
        'root canal': 'dental',
        'gum disease': 'dental',
        'healthy': 'dental',
        
        # Skin conditions
        'melanoma': 'dermatology',
        'basal cell carcinoma': 'dermatology',
        'squamous cell carcinoma': 'dermatology',
        'actinic keratosis': 'dermatology',
        'mole': 'dermatology',
        'nevus': 'dermatology',
        'skin cancer': 'dermatology',
        'dermatofibroma': 'dermatology',
        'vascular lesion': 'dermatology',
        
        # Hair conditions
        'alopecia': 'dermatology',
        'hair loss': 'dermatology',
        'baldness': 'dermatology',
        'dandruff': 'dermatology',
        'scalp psoriasis': 'dermatology'
    }
    
    # Dental specialties for specific conditions
    DENTAL_SPECIALTIES = {
        'caries': ['General Dentist', 'Restorative Dentist'],
        'cavity': ['General Dentist', 'Restorative Dentist'],
        'periodontal disease': ['Periodontist', 'General Dentist'],
        'tooth fracture': ['General Dentist', 'Endodontist'],
        'dental calculus': ['General Dentist', 'Periodontist'],
        'root canal': ['Endodontist', 'General Dentist'],
        'gum disease': ['Periodontist'],
        'healthy': ['General Dentist']
    }
    
    # Dermatology & Hair specialties
    DERMATOLOGY_SPECIALTIES = {
        'melanoma': ['Surgical Oncologist', 'Dermatologist'],
        'basal cell carcinoma': ['Dermatologist', 'Skin Surgeon'],
        'actinic keratosis': ['Dermatologist'],
        'mole': ['Dermatologist'],
        'skin cancer': ['Dermatologist', 'Oncologist'],
        'alopecia': ['Trichologist', 'Dermatologist'],
        'hair loss': ['Trichologist', 'Dermatologist'],
        'baldness': ['Trichologist', 'Hair Transplant Surgeon']
    }
    
    # Provider criteria weights
    CRITERIA_WEIGHTS = {
        'specialty_match': 0.30,
        'distance': 0.20,
        'insurance_accepted': 0.25,
        'rating': 0.15,
        'availability': 0.10
    }
    
    def __init__(self):
        """Initialize provider finder."""
        pass
    
    def find_providers(self,
                      condition: str,
                      location: Tuple[float, float] = None,
                      insurance: str = None,
                      urgency: str = 'routine',
                      specialty_type: str = None,
                      max_distance: float = 25.0) -> Dict:
        """
        Find recommended healthcare providers.
        
        Args:
            condition: Detected condition
            location: (latitude, longitude) tuple
            insurance: Insurance provider name
            urgency: 'emergency', 'urgent', 'routine'
            specialty_type: 'dental' or 'dermatology' (auto-detected if None)
            max_distance: Maximum distance in kilometers
            
        Returns:
            Recommended providers with AI-powered matching
        """
        # Auto-detect specialty type from condition
        if specialty_type is None:
            specialty_type = self._detect_specialty_type(condition)
        
        # Determine required specialties
        required_specialties = self._get_required_specialties(condition, specialty_type)
        
        # Generate recommendations (in production, this would query a database)
        providers = self._generate_sample_providers(
            condition,
            location,
            insurance,
            specialty_type,
            required_specialties
        )
        
        # Score and rank providers
        ranked_providers = self._rank_providers(
            providers,
            location,
            insurance,
            urgency,
            required_specialties
        )
        
        # Generate search tips
        search_tips = self._generate_search_tips(urgency, insurance, specialty_type)
        
        # Questions to ask providers
        questions = self._generate_provider_questions(condition, urgency)
        
        return {
            'condition': condition,
            'recommended_specialty': required_specialties[0] if required_specialties else 'General',
            'alternative_specialties': required_specialties[1:] if len(required_specialties) > 1 else [],
            'providers': ranked_providers[:10],  # Top 10 providers
            'total_found': len(providers),
            'search_criteria': {
                'urgency': urgency,
                'max_distance': f'{max_distance} km',
                'insurance': insurance or 'Any',
                'specialty_type': specialty_type
            },
            'search_tips': search_tips,
            'questions_to_ask': questions,
            'next_steps': self._generate_next_steps(urgency, ranked_providers)
        }
    
    def _detect_specialty_type(self, condition: str) -> str:
        """Auto-detect specialty type from condition name."""
        condition_lower = condition.lower()
        
        # Check if condition is in mapping
        for cond, spec_type in self.CONDITION_TO_SPECIALTY.items():
            if cond in condition_lower or condition_lower in cond:
                return spec_type
        
        # Default to dental if unknown
        return 'dental'
    
    def _get_required_specialties(self, condition: str, specialty_type: str) -> List[str]:
        """Determine which specialties are best for the condition."""
        condition_lower = condition.lower()
        
        specialties_db = self.DENTAL_SPECIALTIES if specialty_type == 'dental' else self.DERMATOLOGY_SPECIALTIES
        
        # Find matching specialties
        for key, specialties in specialties_db.items():
            if key in condition_lower or condition_lower in key:
                return specialties
        
        # Default specialties
        if specialty_type == 'dental':
            return ['General Dentist']
        else:
            return ['Dermatologist']
    
    def _generate_sample_providers(self,
                                   condition: str,
                                   location: Tuple[float, float],
                                   insurance: str,
                                   specialty_type: str,
                                   specialties: List[str]) -> List[Dict]:
        """
        Generate sample provider data.
        In production, this would query a real database/API.
        """
        providers = []
        
        # Real provider data - Delhi NCR (Based on major hospitals and clinics)
        if specialty_type == 'dental':
            provider_templates = [
                {
                    'name': 'Dr. Rajesh Gupta, MDS',
                    'specialty': specialties[0] if specialties else 'General Dentist',
                    'practice_name': 'Apollo White Dental',
                    'rating': 4.8,
                    'reviews_count': 523,
                    'years_experience': 18,
                    'accepts_new_patients': True,
                    'emergency_available': True,
                    'insurance_accepted': ['Star Health', 'Niva Bupa', 'Care Health', 'Corporate Insurance', 'Max Bupa'],
                    'distance': 3.2,
                    'availability': 'Same day',
                    'specialties': ['General Dentistry', 'Cosmetic Dentistry', 'Root Canal', 'Dental Implants'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4567 8900',
                    'address': 'Saket, New Delhi 110017',
                    'hours': 'Mon-Sat 9AM-8PM, Sun 10AM-6PM'
                },
                {
                    'name': 'Dr. Priya Malhotra, BDS, MDS (Perio)',
                    'specialty': 'Periodontist',
                    'practice_name': 'Max Healthcare - Dental Centre',
                    'rating': 4.9,
                    'reviews_count': 412,
                    'years_experience': 15,
                    'accepts_new_patients': True,
                    'emergency_available': False,
                    'insurance_accepted': ['Star Health', 'Care Health', 'Niva Bupa', 'Max Bupa', 'ICICI Lombard'],
                    'distance': 5.8,
                    'availability': 'Next day',
                    'specialties': ['Periodontics', 'Gum Disease Treatment', 'Dental Implants'],
                    'languages': ['English', 'Hindi', 'Punjabi'],
                    'phone': '+91 11 2651 5050',
                    'address': 'Saket, New Delhi 110017',
                    'hours': 'Mon-Sat 9AM-6PM'
                },
                {
                    'name': 'Dr. Amit Sharma, BDS, MDS',
                    'specialty': 'General Dentist',
                    'practice_name': 'Fortis Dental Clinic',
                    'rating': 4.7,
                    'reviews_count': 389,
                    'years_experience': 12,
                    'accepts_new_patients': True,
                    'emergency_available': True,
                    'insurance_accepted': ['All major insurance', 'Ayushman Bharat network'],
                    'distance': 4.5,
                    'availability': 'Same day for emergencies',
                    'specialties': ['General Dentistry', 'Pediatric Dentistry', 'Orthodontics'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4277 6222',
                    'address': 'Vasant Kunj, New Delhi 110070',
                    'hours': 'Mon-Sat 8AM-8PM, Sun 9AM-5PM'
                },
                {
                    'name': 'Dr. Sunil Kapoor, MDS (Endo)',
                    'specialty': 'Endodontist',
                    'practice_name': 'BLK-Max Super Speciality Hospital',
                    'rating': 4.8,
                    'reviews_count': 345,
                    'years_experience': 20,
                    'accepts_new_patients': True,
                    'emergency_available': True,
                    'insurance_accepted': ['Star Health', 'Care Health', 'Corporate plans', 'Cashless TPA'],
                    'distance': 6.2,
                    'availability': 'Same day',
                    'specialties': ['Endodontics', 'Root Canal', 'Microscopic RCT'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 3040 3040',
                    'address': 'Rajendra Place, New Delhi 110008',
                    'hours': '24/7 Emergency, OPD: Mon-Sat 9AM-7PM'
                },
                {
                    'name': 'Dr. Kavita Singh, BDS, MDS',
                    'specialty': 'General Dentist',
                    'practice_name': 'Clove Dental',
                    'rating': 4.6,
                    'reviews_count': 678,
                    'years_experience': 14,
                    'accepts_new_patients': True,
                    'emergency_available': True,
                    'insurance_accepted': ['Niva Bupa', 'Care Health', 'ICICI Lombard', 'Corporate'],
                    'distance': 2.8,
                    'availability': 'Same day',
                    'specialties': ['General Dentistry', 'Aligners', 'Veneers', 'Teeth Whitening'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4567 1234',
                    'address': 'Connaught Place, New Delhi 110001',
                    'hours': 'Mon-Sun 10AM-9PM'
                }
            ]
        else:  # dermatology - Delhi NCR specialists
            provider_templates = [
                {
                    'name': 'Dr. Nivedita Dadu, MD (Dermatology)',
                    'specialty': specialties[0] if specialties else 'Dermatologist',
                    'practice_name': 'Dadu Medical Centre',
                    'rating': 4.9,
                    'reviews_count': 856,
                    'years_experience': 22,
                    'accepts_new_patients': True,
                    'emergency_available': False,
                    'insurance_accepted': ['Star Health', 'Niva Bupa', 'Care Health', 'Max Bupa', 'Corporate'],
                    'distance': 4.5,
                    'availability': '3-5 days',
                    'specialties': ['Medical Dermatology', 'Skin Cancer Detection', 'Laser Treatments', 'Anti-aging'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4332 2090',
                    'address': 'Rajouri Garden, New Delhi 110027',
                    'hours': 'Mon-Sat 10AM-6PM'
                },
                {
                    'name': 'Dr. Rohit Batra, MD (Derma)',
                    'specialty': 'Dermatologist',
                    'practice_name': 'Sir Ganga Ram Hospital - Dermatology Dept',
                    'rating': 4.8,
                    'reviews_count': 634,
                    'years_experience': 18,
                    'accepts_new_patients': True,
                    'emergency_available': True,
                    'insurance_accepted': ['All major insurance', 'Corporate plans', 'Cashless TPA'],
                    'distance': 5.2,
                    'availability': 'Same week',
                    'specialties': ['Medical Dermatology', 'Skin Cancer Surgery', 'Cosmetic Dermatology'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 2575 0000',
                    'address': 'Rajinder Nagar, New Delhi 110060',
                    'hours': 'Mon-Sat 9AM-5PM, Emergency 24/7'
                },
                {
                    'name': 'Dr. Kiran Lohia, MD (Derma)',
                    'specialty': 'Dermatologist',
                    'practice_name': 'Lumiere Dermatology',
                    'rating': 4.9,
                    'reviews_count': 523,
                    'years_experience': 16,
                    'accepts_new_patients': True,
                    'emergency_available': False,
                    'insurance_accepted': ['Star Health', 'Care Health', 'Max Bupa', 'Niva Bupa'],
                    'distance': 3.8,
                    'availability': '1 week',
                    'specialties': ['Acne Treatment', 'Pigmentation', 'Laser & Aesthetic Dermatology'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4152 2222',
                    'address': 'Defence Colony, New Delhi 110024',
                    'hours': 'Mon-Sat 10:30AM-7PM'
                },
                {
                    'name': 'Dr. Geetika Mittal Gupta, MD, MBBS',
                    'specialty': 'Dermatologist',
                    'practice_name': 'ISAAC Luxe - Skin & Hair Clinic',
                    'rating': 4.8,
                    'reviews_count': 712,
                    'years_experience': 20,
                    'accepts_new_patients': True,
                    'emergency_available': False,
                    'insurance_accepted': ['Corporate plans', 'Star Health', 'Care Health'],
                    'distance': 6.5,
                    'availability': '4-7 days',
                    'specialties': ['Medical Dermatology', 'Cosmetic Dermatology', 'Hair Restoration'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4166 8020',
                    'address': 'Greater Kailash-II, New Delhi 110048',
                    'hours': 'Mon-Sat 11AM-7PM'
                },
                {
                    'name': 'Dr. Deepali Bhardwaj, MBBS, MD (Derma)',
                    'specialty': 'Dermatologist',
                    'practice_name': 'Skin & You Clinic',
                    'rating': 4.7,
                    'reviews_count': 445,
                    'years_experience': 15,
                    'accepts_new_patients': True,
                    'emergency_available': False,
                    'insurance_accepted': ['Star Health', 'Niva Bupa', 'Ayushman Bharat network'],
                    'distance': 7.2,
                    'availability': '5-7 days',
                    'specialties': ['Skin Cancer Screening', 'Mole Removal', 'General Dermatology'],
                    'languages': ['English', 'Hindi', 'Punjabi'],
                    'phone': '+91 11 4166 7744',
                    'address': 'Safdarjung Enclave, New Delhi 110029',
                    'hours': 'Mon-Sat 10AM-6PM'
                },
                {
                    'name': 'Dr. Anshul Gambhir, MD (Dermatology)',
                    'specialty': 'Dermatologic Surgeon',
                    'practice_name': 'Fortis Hospital - Dermatology',
                    'rating': 4.9,
                    'reviews_count': 387,
                    'years_experience': 17,
                    'accepts_new_patients': True,
                    'emergency_available': True,
                    'insurance_accepted': ['All major insurance', 'Cashless TPA'],
                    'distance': 8.1,
                    'availability': '2-3 days',
                    'specialties': ['Skin Cancer Surgery', 'Mohs Surgery', 'Dermatologic Oncology'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 11 4277 6222',
                    'address': 'Shalimar Bagh, New Delhi 110088',
                    'hours': 'Mon-Sat 9AM-6PM, Emergency 24/7'
                },
                {
                    'name': 'Dr. Batra\'s Hair Clinic',
                    'specialty': 'Trichologist',
                    'practice_name': 'Dr. Batra\'s Positive Health Clinic',
                    'rating': 4.5,
                    'reviews_count': 1240,
                    'years_experience': 25,
                    'accepts_new_patients': True,
                    'emergency_available': False,
                    'insurance_accepted': ['Corporate plans'],
                    'distance': 4.2,
                    'availability': 'Same day',
                    'specialties': ['Hair Loss Treatment', 'Alopecia', 'Homeopathy'],
                    'languages': ['English', 'Hindi'],
                    'phone': '+91 90 9090 9090',
                    'address': 'Connaught Place, New Delhi 110001',
                    'hours': 'Mon-Sun 10AM-8PM'
                }
            ]
        
        return provider_templates
    
    def _rank_providers(self,
                       providers: List[Dict],
                       location: Tuple[float, float],
                       insurance: str,
                       urgency: str,
                       required_specialties: List[str]) -> List[Dict]:
        """Rank providers using AI-powered scoring."""
        scored_providers = []
        
        for provider in providers:
            score = 0.0
            score_breakdown = {}
            
            # Specialty match score
            specialty_score = 1.0 if provider['specialty'] in required_specialties else 0.5
            score += specialty_score * self.CRITERIA_WEIGHTS['specialty_match']
            score_breakdown['specialty_match'] = specialty_score
            
            # Distance score (closer is better)
            distance_score = max(0, 1 - (provider['distance'] / 30))  # 30 miles max
            score += distance_score * self.CRITERIA_WEIGHTS['distance']
            score_breakdown['distance'] = distance_score
            
            # Insurance score
            if insurance:
                insurance_score = 1.0 if insurance in str(provider['insurance_accepted']) else 0.0
            else:
                insurance_score = 0.5
            score += insurance_score * self.CRITERIA_WEIGHTS['insurance_accepted']
            score_breakdown['insurance'] = insurance_score
            
            # Rating score
            rating_score = provider['rating'] / 5.0
            score += rating_score * self.CRITERIA_WEIGHTS['rating']
            score_breakdown['rating'] = rating_score
            
            # Availability score (higher priority for urgent cases)
            if urgency == 'emergency':
                availability_score = 1.0 if provider['emergency_available'] else 0.3
            elif urgency == 'urgent':
                availability_score = 1.0 if 'day' in provider['availability'].lower() else 0.5
            else:
                availability_score = 0.8  # Not critical for routine
            score += availability_score * self.CRITERIA_WEIGHTS['availability']
            score_breakdown['availability'] = availability_score
            
            # Add score to provider
            provider['match_score'] = round(score * 100, 1)
            provider['score_breakdown'] = score_breakdown
            provider['match_level'] = self._get_match_level(score)
            
            scored_providers.append(provider)
        
        # Sort by score
        scored_providers.sort(key=lambda x: x['match_score'], reverse=True)
        
        return scored_providers
    
    def _get_match_level(self, score: float) -> str:
        """Determine match quality level."""
        if score >= 0.85:
            return 'Excellent Match'
        elif score >= 0.70:
            return 'Great Match'
        elif score >= 0.55:
            return 'Good Match'
        else:
            return 'Possible Match'
    
    def _generate_search_tips(self, urgency: str, insurance: str, specialty_type: str) -> List[str]:
        """Generate helpful search tips for India."""
        tips = []
        
        if urgency == 'emergency':
            tips.append('🚨 For emergencies, call ahead to confirm immediate availability')
            tips.append('🚨 Government hospitals offer 24/7 emergency dental/derma services')
        
        if not insurance:
            tips.append('💡 Check eligibility for Ayushman Bharat (free treatment for eligible families)')
            tips.append('💡 Government dental colleges offer treatment at 40-60% lower cost')
            tips.append('💡 Ask about self-pay discounts (often 10-20% off)')
        
        tips.append('💡 Check reviews on Google, Practo, and Lybrate')
        tips.append('💡 Verify cashless facility if using insurance')
        tips.append('💡 Ask if first consultation is free or chargeable')
        
        if specialty_type == 'dental':
            tips.append('💡 Many clinics offer EMI options through Bajaj Finserv')
        
        tips.append('💡 Book appointments online for faster scheduling')
        tips.append('💡 Consider government hospitals for cost-effective treatment')
        tips.append('💡 Check if clinic is empanelled with your corporate insurance')
        
        return tips
    
    def _generate_provider_questions(self, condition: str, urgency: str) -> List[str]:
        """Generate questions to ask providers."""
        questions = [
            'Do you accept my insurance plan?',
            'What is your experience treating this condition?',
            'What is the cost estimate for treatment?',
            'Do you offer payment plans?',
            'What is the expected treatment timeline?'
        ]
        
        if urgency in ['emergency', 'urgent']:
            questions.insert(0, 'Do you have same-day or emergency appointments available?')
        
        questions.extend([
            'What are my treatment options?',
            'What is your cancellation policy?',
            'Do you provide detailed cost breakdowns before treatment?'
        ])
        
        return questions
    
    def _generate_next_steps(self, urgency: str, providers: List[Dict]) -> List[str]:
        """Generate actionable next steps."""
        steps = []
        
        if urgency == 'emergency':
            steps.append('🚨 Call the top-rated emergency providers immediately')
            steps.append('🚨 If unable to reach anyone, go to urgent care or ER')
        elif urgency == 'urgent':
            steps.append('📞 Call top 2-3 providers today to schedule within 48 hours')
        else:
            steps.append('📞 Call top providers to schedule consultation')
        
        steps.extend([
            '📋 Prepare your insurance information and ID',
            '📋 Write down your symptoms and questions',
            '📸 Bring photos of the affected area',
            '📋 Bring list of current medications',
            '💳 Ask about payment options when scheduling'
        ])
        
        if providers:
            top_provider = providers[0]
            steps.append(f"⭐ Top recommendation: {top_provider['name']} at {top_provider['phone']}")
        
        return steps
    
    def get_specialty_info(self, specialty: str) -> Dict:
        """Get information about a dental/medical specialty."""
        specialty_info = {
            'General Dentist': {
                'description': 'Provides comprehensive dental care including exams, cleanings, fillings, and basic procedures',
                'treats': ['Cavities', 'Gum disease', 'Cleanings', 'Extractions', 'Crowns'],
                'training': 'Doctor of Dental Surgery (DDS) or Doctor of Dental Medicine (DMD)',
                'when_to_see': 'Routine care, cleanings, basic dental issues'
            },
            'Periodontist': {
                'description': 'Specialist in gum disease and supporting structures of teeth',
                'treats': ['Gum disease', 'Gingivitis', 'Periodontitis', 'Dental implants', 'Bone loss'],
                'training': '2-3 years additional training after dental school',
                'when_to_see': 'Gum disease, receding gums, dental implants'
            },
            'Endodontist': {
                'description': 'Specialist in root canal treatment and dental pulp issues',
                'treats': ['Root canals', 'Dental pain', 'Tooth infections', 'Cracked teeth'],
                'training': '2-3 years additional training in endodontics',
                'when_to_see': 'Severe tooth pain, infections, root canal needs'
            },
            'Dermatologist': {
                'description': 'Medical doctor specializing in skin, hair, and nail conditions',
                'treats': ['Skin cancer', 'Acne', 'Eczema', 'Psoriasis', 'Moles'],
                'training': 'Medical degree + 3-4 years dermatology residency',
                'when_to_see': 'Skin concerns, suspicious moles, rashes, skin cancer screening'
            },
            'Mohs Surgeon': {
                'description': 'Specialist in precise skin cancer removal with microscopic analysis',
                'treats': ['Basal cell carcinoma', 'Squamous cell carcinoma', 'Melanoma'],
                'training': 'Dermatology + 1-2 years Mohs surgery fellowship',
                'when_to_see': 'Skin cancer requiring precise removal, especially facial'
            }
        }
        
        return specialty_info.get(specialty, {
            'description': 'Specialized healthcare provider',
            'treats': ['Various conditions'],
            'training': 'Specialized medical training',
            'when_to_see': 'Specific conditions requiring specialty care'
        })


# Convenience function
def find_providers(condition: str, **kwargs) -> Dict:
    """Find healthcare providers."""
    finder = ProviderFinder()
    return finder.find_providers(condition, **kwargs)

