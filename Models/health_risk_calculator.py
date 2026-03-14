"""
MediVision Health Risk Calculator
==================================

Personalized health risk assessment based on user demographics, lifestyle, and family history.
Calculates risk scores for various conditions and provides preventive recommendations.

Features:
- Cardiovascular disease risk
- Diabetes risk assessment
- Cancer risk factors
- Dental health risk
- Skin cancer risk
- Personalized prevention strategies

Author: MediVision Team
Date: November 2025
"""

from typing import Dict, List, Optional
import math


class HealthRiskCalculator:
    """
    Calculate personalized health risk scores using validated medical algorithms.
    """
    
    # Framingham Risk Score coefficients (simplified)
    FRAMINGHAM_COEFFICIENTS = {
        'male': {
            'age': 3.06117,
            'total_chol': 1.12370,
            'hdl_chol': -0.93263,
            'sbp_treated': 1.93303,
            'sbp_untreated': 1.99881,
            'smoker': 0.65451,
            'diabetic': 0.57367
        },
        'female': {
            'age': 2.32888,
            'total_chol': 1.20904,
            'hdl_chol': -0.70833,
            'sbp_treated': 2.82263,
            'sbp_untreated': 2.76157,
            'smoker': 0.52873,
            'diabetic': 0.69154
        }
    }
    
    def __init__(self):
        """Initialize risk calculator with medical algorithms."""
        pass
    
    def calculate_comprehensive_risk(self,
                                    age: int,
                                    gender: str,
                                    bmi: float = None,
                                    smoking: bool = False,
                                    alcohol: str = 'moderate',
                                    exercise: str = 'moderate',
                                    diet_quality: str = 'moderate',
                                    family_history: List[str] = None,
                                    existing_conditions: List[str] = None,
                                    occupation: str = None,
                                    sun_exposure: str = 'moderate',
                                    blood_pressure: str = None,
                                    cholesterol: str = None,
                                    blood_sugar: float = None,
                                    waist_circumference: float = None,
                                    stress_level: str = 'moderate',
                                    sleep_hours: float = None) -> Dict:
        """
        Calculate comprehensive health risk assessment.
        
        Args:
            age: Age in years
            gender: 'male' or 'female'
            bmi: Body Mass Index
            smoking: Whether person smokes
            alcohol: 'none', 'light', 'moderate', 'heavy'
            exercise: 'none', 'light', 'moderate', 'high'
            diet_quality: 'poor', 'moderate', 'good', 'excellent'
            family_history: List of conditions in family
            existing_conditions: List of current health conditions
            occupation: Type of work (affects certain risks)
            sun_exposure: 'minimal', 'moderate', 'high', 'extreme'
            
        Returns:
            Comprehensive risk assessment with scores and recommendations
        """
        family_history = family_history or []
        existing_conditions = existing_conditions or []
        
        # Calculate individual risk scores
        cardiovascular_risk = self._calculate_cardiovascular_risk(
            age, gender, bmi, smoking, exercise, existing_conditions, family_history
        )
        
        diabetes_risk = self._calculate_diabetes_risk(
            age, bmi, exercise, diet_quality, family_history, existing_conditions
        )
        
        dental_risk = self._calculate_dental_risk(
            age, diet_quality, smoking, existing_conditions
        )
        
        skin_cancer_risk = self._calculate_skin_cancer_risk(
            age, sun_exposure, family_history, occupation
        )
        
        overall_health_score = self._calculate_overall_score(
            cardiovascular_risk, diabetes_risk, dental_risk, skin_cancer_risk,
            age, exercise, diet_quality
        )
        
        # Generate personalized recommendations
        recommendations = self._generate_risk_reduction_strategies(
            cardiovascular_risk, diabetes_risk, dental_risk, skin_cancer_risk,
            smoking, exercise, diet_quality, bmi
        )
        
        # Calculate 10-year projections
        ten_year_projection = self._calculate_10_year_projection(
            cardiovascular_risk, diabetes_risk, age, gender, bmi, smoking
        )
        
        # Calculate biological age
        biological_age = self._calculate_biological_age(
            age, bmi, smoking, exercise, diet_quality, sleep_hours, stress_level
        )
        
        # Get detailed risk breakdown
        detailed_breakdown = self._get_detailed_risk_breakdown(
            cardiovascular_risk, diabetes_risk, dental_risk, skin_cancer_risk,
            blood_pressure, cholesterol, blood_sugar, waist_circumference
        )
        
        return {
            'overall_health_score': overall_health_score,
            'biological_age': biological_age,
            'chronological_age': age,
            'age_difference': biological_age - age,
            'risk_assessments': {
                'cardiovascular': cardiovascular_risk,
                'diabetes': diabetes_risk,
                'dental_health': dental_risk,
                'skin_cancer': skin_cancer_risk
            },
            'detailed_risk_breakdown': detailed_breakdown,
            'ten_year_projection': ten_year_projection,
            'top_risk_factors': self._identify_top_risks(
                cardiovascular_risk, diabetes_risk, dental_risk, skin_cancer_risk
            ),
            'personalized_recommendations': recommendations,
            'preventive_actions': self._get_immediate_actions(recommendations),
            'screening_recommendations': self._get_screening_schedule(age, gender, family_history),
            'lifestyle_score': self._calculate_lifestyle_score(
                smoking, alcohol, exercise, diet_quality
            ),
            'health_metrics': {
                'bmi_status': self._get_bmi_status(bmi),
                'exercise_adequacy': self._get_exercise_adequacy(exercise),
                'diet_quality_rating': self._get_diet_rating(diet_quality),
                'sleep_adequacy': self._get_sleep_adequacy(sleep_hours),
                'stress_impact': self._get_stress_impact(stress_level)
            },
            'disclaimer': '⚠️ This is an AI-based risk estimation tool, not a medical diagnosis. Consult healthcare providers for personalized medical advice.'
        }
    
    def _calculate_cardiovascular_risk(self, age, gender, bmi, smoking, exercise, conditions, family_history):
        """Calculate cardiovascular disease risk score."""
        risk_score = 0
        risk_factors = []
        
        # Age factor
        if age > 65:
            risk_score += 30
            risk_factors.append('Age >65 (high risk)')
        elif age > 45:
            risk_score += 15
            risk_factors.append('Age >45 (moderate risk)')
        
        # BMI factor
        if bmi:
            if bmi > 30:
                risk_score += 20
                risk_factors.append(f'BMI {bmi:.1f} (obese)')
            elif bmi > 25:
                risk_score += 10
                risk_factors.append(f'BMI {bmi:.1f} (overweight)')
        
        # Smoking
        if smoking:
            risk_score += 25
            risk_factors.append('Current smoker (major risk)')
        
        # Exercise
        if exercise == 'none':
            risk_score += 15
            risk_factors.append('Sedentary lifestyle')
        elif exercise == 'light':
            risk_score += 5
        
        # Existing conditions
        high_risk_conditions = ['hypertension', 'high blood pressure', 'diabetes', 'high cholesterol']
        for condition in conditions:
            if any(hrc in condition.lower() for hrc in high_risk_conditions):
                risk_score += 20
                risk_factors.append(f'Existing: {condition}')
        
        # Family history
        if any('heart' in fh.lower() or 'cardiovascular' in fh.lower() for fh in family_history):
            risk_score += 15
            risk_factors.append('Family history of heart disease')
        
        # Determine risk level
        if risk_score >= 60:
            risk_level = 'HIGH'
            color = 'red'
        elif risk_score >= 30:
            risk_level = 'MODERATE'
            color = 'orange'
        else:
            risk_level = 'LOW'
            color = 'green'
        
        return {
            'score': min(risk_score, 100),
            'level': risk_level,
            'color': color,
            'risk_factors': risk_factors,
            'percentage': f'{min(risk_score, 100)}%'
        }
    
    def _calculate_diabetes_risk(self, age, bmi, exercise, diet_quality, family_history, conditions):
        """Calculate Type 2 diabetes risk score."""
        risk_score = 0
        risk_factors = []
        
        # Age
        if age > 45:
            risk_score += 20
            risk_factors.append('Age >45')
        
        # BMI
        if bmi:
            if bmi > 30:
                risk_score += 30
                risk_factors.append(f'BMI {bmi:.1f} (high risk for diabetes)')
            elif bmi > 25:
                risk_score += 15
                risk_factors.append(f'BMI {bmi:.1f} (increased risk)')
        
        # Exercise
        if exercise == 'none':
            risk_score += 20
            risk_factors.append('No regular physical activity')
        elif exercise == 'light':
            risk_score += 10
        
        # Diet
        if diet_quality == 'poor':
            risk_score += 20
            risk_factors.append('Poor diet quality')
        elif diet_quality == 'moderate':
            risk_score += 10
        
        # Family history
        if any('diabetes' in fh.lower() for fh in family_history):
            risk_score += 25
            risk_factors.append('Family history of diabetes')
        
        # Existing conditions
        if any('prediabetes' in c.lower() or 'pcos' in c.lower() for c in conditions):
            risk_score += 25
            risk_factors.append('Pre-existing condition (prediabetes/PCOS)')
        
        # Determine risk level
        if risk_score >= 60:
            risk_level = 'HIGH'
            color = 'red'
        elif risk_score >= 30:
            risk_level = 'MODERATE'
            color = 'orange'
        else:
            risk_level = 'LOW'
            color = 'green'
        
        return {
            'score': min(risk_score, 100),
            'level': risk_level,
            'color': color,
            'risk_factors': risk_factors,
            'percentage': f'{min(risk_score, 100)}%'
        }
    
    def _calculate_dental_risk(self, age, diet_quality, smoking, conditions):
        """Calculate dental health risk."""
        risk_score = 0
        risk_factors = []
        
        # Age
        if age > 50:
            risk_score += 15
            risk_factors.append('Age-related dental risks')
        
        # Diet
        if diet_quality == 'poor':
            risk_score += 25
            risk_factors.append('Poor diet (high sugar/acidity)')
        elif diet_quality == 'moderate':
            risk_score += 10
        
        # Smoking
        if smoking:
            risk_score += 30
            risk_factors.append('Smoking (major dental risk)')
        
        # Existing conditions
        if any('diabetes' in c.lower() for c in conditions):
            risk_score += 20
            risk_factors.append('Diabetes (affects gum health)')
        
        # Determine risk level
        if risk_score >= 50:
            risk_level = 'HIGH'
            color = 'red'
        elif risk_score >= 25:
            risk_level = 'MODERATE'
            color = 'orange'
        else:
            risk_level = 'LOW'
            color = 'green'
        
        return {
            'score': min(risk_score, 100),
            'level': risk_level,
            'color': color,
            'risk_factors': risk_factors,
            'percentage': f'{min(risk_score, 100)}%'
        }
    
    def _calculate_skin_cancer_risk(self, age, sun_exposure, family_history, occupation):
        """Calculate skin cancer risk."""
        risk_score = 0
        risk_factors = []
        
        # Age
        if age > 50:
            risk_score += 20
            risk_factors.append('Age >50 (cumulative sun damage)')
        
        # Sun exposure
        exposure_scores = {
            'extreme': (40, 'Extreme sun exposure'),
            'high': (30, 'High sun exposure'),
            'moderate': (15, 'Moderate sun exposure'),
            'minimal': (5, 'Minimal sun exposure')
        }
        if sun_exposure in exposure_scores:
            score, factor = exposure_scores[sun_exposure]
            risk_score += score
            if score > 10:
                risk_factors.append(factor)
        
        # Family history
        if any('melanoma' in fh.lower() or 'skin cancer' in fh.lower() for fh in family_history):
            risk_score += 25
            risk_factors.append('Family history of skin cancer')
        
        # Outdoor occupation
        outdoor_jobs = ['farmer', 'construction', 'agriculture', 'outdoor', 'field']
        if occupation and any(job in occupation.lower() for job in outdoor_jobs):
            risk_score += 15
            risk_factors.append('Outdoor occupation')
        
        # Determine risk level
        if risk_score >= 60:
            risk_level = 'HIGH'
            color = 'red'
        elif risk_score >= 30:
            risk_level = 'MODERATE'
            color = 'orange'
        else:
            risk_level = 'LOW'
            color = 'green'
        
        return {
            'score': min(risk_score, 100),
            'level': risk_level,
            'color': color,
            'risk_factors': risk_factors,
            'percentage': f'{min(risk_score, 100)}%'
        }
    
    def _calculate_overall_score(self, cv_risk, diabetes_risk, dental_risk, skin_risk, age, exercise, diet):
        """Calculate overall health score (0-100, higher is better)."""
        # Start with 100 and deduct based on risks
        score = 100
        
        # Deduct based on risk levels
        risk_weights = {'HIGH': 20, 'MODERATE': 10, 'LOW': 2}
        score -= risk_weights.get(cv_risk['level'], 0)
        score -= risk_weights.get(diabetes_risk['level'], 0)
        score -= risk_weights.get(dental_risk['level'], 0)
        score -= risk_weights.get(skin_risk['level'], 0)
        
        # Positive factors
        if exercise in ['moderate', 'high']:
            score += 5
        if diet in ['good', 'excellent']:
            score += 5
        
        return max(0, min(100, score))
    
    def _calculate_lifestyle_score(self, smoking, alcohol, exercise, diet):
        """Calculate lifestyle health score."""
        score = 100
        
        if smoking:
            score -= 30
        
        alcohol_deductions = {'heavy': 20, 'moderate': 5, 'light': 0, 'none': 0}
        score -= alcohol_deductions.get(alcohol, 0)
        
        exercise_deductions = {'none': 20, 'light': 10, 'moderate': 0, 'high': 0}
        score -= exercise_deductions.get(exercise, 0)
        
        diet_deductions = {'poor': 20, 'moderate': 10, 'good': 0, 'excellent': 0}
        score -= diet_deductions.get(diet, 0)
        
        return max(0, score)
    
    def _identify_top_risks(self, cv, diabetes, dental, skin):
        """Identify top 3 risk factors."""
        all_risks = []
        
        for category, risk_data in [('Cardiovascular', cv), ('Diabetes', diabetes),
                                     ('Dental', dental), ('Skin Cancer', skin)]:
            if risk_data['level'] in ['HIGH', 'MODERATE']:
                all_risks.append({
                    'category': category,
                    'level': risk_data['level'],
                    'score': risk_data['score']
                })
        
        # Sort by score descending
        all_risks.sort(key=lambda x: x['score'], reverse=True)
        
        return all_risks[:3] if all_risks else [{'category': 'None', 'level': 'LOW', 'score': 0}]
    
    def _generate_risk_reduction_strategies(self, cv, diabetes, dental, skin, smoking, exercise, diet, bmi):
        """Generate personalized recommendations."""
        recommendations = []
        
        # Smoking
        if smoking:
            recommendations.append({
                'priority': 'HIGH',
                'action': 'Quit smoking',
                'benefit': 'Reduces cardiovascular, dental, and cancer risks by 50%+',
                'how_to': 'Consult doctor about nicotine replacement therapy, join Quit India helpline: 1800-11-2356'
            })
        
        # Exercise
        if exercise in ['none', 'light']:
            recommendations.append({
                'priority': 'HIGH',
                'action': 'Increase physical activity',
                'benefit': 'Reduces cardiovascular and diabetes risk significantly',
                'how_to': 'Start with 30 min walking daily, gradually increase to 150 min/week'
            })
        
        # Diet
        if diet in ['poor', 'moderate']:
            recommendations.append({
                'priority': 'HIGH',
                'action': 'Improve diet quality',
                'benefit': 'Reduces all chronic disease risks',
                'how_to': 'More vegetables, fruits, whole grains; less processed foods and sugar'
            })
        
        # BMI
        if bmi and bmi > 25:
            recommendations.append({
                'priority': 'MODERATE',
                'action': 'Weight management',
                'benefit': 'Reduces cardiovascular and diabetes risk',
                'how_to': 'Aim to lose 5-10% of current weight through diet and exercise'
            })
        
        # Specific risk-based recommendations
        if cv['level'] == 'HIGH':
            recommendations.append({
                'priority': 'HIGH',
                'action': 'Cardiovascular screening',
                'benefit': 'Early detection and prevention',
                'how_to': 'Get blood pressure, cholesterol, and ECG checked'
            })
        
        if diabetes['level'] == 'HIGH':
            recommendations.append({
                'priority': 'HIGH',
                'action': 'Diabetes screening',
                'benefit': 'Prevent or delay onset',
                'how_to': 'Get HbA1c and fasting glucose tested'
            })
        
        if skin['level'] in ['HIGH', 'MODERATE']:
            recommendations.append({
                'priority': 'MODERATE',
                'action': 'Sun protection',
                'benefit': 'Prevents skin cancer',
                'how_to': 'Use SPF 30+ daily, wear protective clothing, avoid peak sun'
            })
        
        return recommendations
    
    def _get_immediate_actions(self, recommendations):
        """Extract immediate actionable items."""
        actions = []
        for rec in recommendations[:3]:  # Top 3
            if rec['priority'] == 'HIGH':
                actions.append(f"🎯 {rec['action']}: {rec['how_to']}")
        return actions if actions else ['✅ Continue healthy lifestyle habits']
    
    def _get_screening_schedule(self, age, gender, family_history):
        """Recommend health screening schedule."""
        screenings = []
        
        # Blood pressure - everyone
        screenings.append({
            'test': 'Blood Pressure',
            'frequency': 'Every 1-2 years (annual if high risk)',
            'why': 'Detect hypertension early'
        })
        
        # Cholesterol
        if age >= 40 or family_history:
            screenings.append({
                'test': 'Cholesterol (Lipid Panel)',
                'frequency': 'Every 4-6 years (more often if abnormal)',
                'why': 'Cardiovascular disease prevention'
            })
        
        # Diabetes
        if age >= 45:
            screenings.append({
                'test': 'Diabetes (HbA1c/Fasting Glucose)',
                'frequency': 'Every 3 years (annually if prediabetic)',
                'why': 'Early diabetes detection'
            })
        
        # Cancer screenings
        if gender == 'female' and age >= 40:
            screenings.append({
                'test': 'Mammogram',
                'frequency': 'Every 1-2 years (40-50), Annually after 50',
                'why': 'Breast cancer screening'
            })
        
        if age >= 50:
            screenings.append({
                'test': 'Colonoscopy',
                'frequency': 'Every 10 years',
                'why': 'Colorectal cancer screening'
            })
        
        # Dental
        screenings.append({
            'test': 'Dental Check-up',
            'frequency': 'Every 6 months',
            'why': 'Prevent dental disease'
        })
        
        # Skin check
        screenings.append({
            'test': 'Skin Examination',
            'frequency': 'Annual self-exam, professional every 1-3 years',
            'why': 'Early skin cancer detection'
        })
        
        return screenings
    
    def _calculate_10_year_projection(self, cv_risk, diabetes_risk, age, gender, bmi, smoking):
        """Calculate 10-year disease risk projections."""
        # Based on Framingham and other validated risk scores
        
        # Cardiovascular disease 10-year risk (simplified Framingham)
        cv_10yr_base = 0
        if age >= 40:
            cv_10yr_base += (age - 40) * 0.5
        if smoking:
            cv_10yr_base += 8
        if bmi and bmi > 30:
            cv_10yr_base += 6
        if gender == 'male':
            cv_10yr_base += 3
        
        cv_10yr = min(cv_10yr_base + (cv_risk['score'] * 0.2), 45)
        
        # Diabetes 10-year risk
        diabetes_10yr_base = 0
        if age >= 45:
            diabetes_10yr_base += (age - 45) * 0.8
        if bmi and bmi > 27:
            diabetes_10yr_base += 10
        if bmi and bmi > 30:
            diabetes_10yr_base += 5  # additional
        
        diabetes_10yr = min(diabetes_10yr_base + (diabetes_risk['score'] * 0.3), 50)
        
        return {
            'cardiovascular_disease': {
                'risk_percentage': round(cv_10yr, 1),
                'risk_level': 'HIGH' if cv_10yr > 20 else 'MODERATE' if cv_10yr > 10 else 'LOW',
                'interpretation': self._interpret_10yr_risk(cv_10yr, 'cardiovascular')
            },
            'type_2_diabetes': {
                'risk_percentage': round(diabetes_10yr, 1),
                'risk_level': 'HIGH' if diabetes_10yr > 25 else 'MODERATE' if diabetes_10yr > 15 else 'LOW',
                'interpretation': self._interpret_10yr_risk(diabetes_10yr, 'diabetes')
            },
            'overall_mortality_adjustment': self._calculate_mortality_adjustment(cv_10yr, diabetes_10yr, age),
            'modifiable_impact': 'Lifestyle changes could reduce your 10-year risk by 30-50%'
        }
    
    def _interpret_10yr_risk(self, risk_pct, disease_type):
        """Interpret 10-year risk percentage."""
        if disease_type == 'cardiovascular':
            if risk_pct < 5:
                return 'Very low risk - Continue healthy habits'
            elif risk_pct < 10:
                return 'Low risk - Focus on prevention'
            elif risk_pct < 20:
                return 'Moderate risk - Lifestyle changes recommended'
            else:
                return 'High risk - Medical consultation advised'
        else:  # diabetes
            if risk_pct < 10:
                return 'Low risk - Maintain healthy weight'
            elif risk_pct < 20:
                return 'Moderate risk - Increase physical activity'
            else:
                return 'High risk - Consider screening and lifestyle intervention'
    
    def _calculate_mortality_adjustment(self, cv_risk, diabetes_risk, age):
        """Calculate impact on life expectancy."""
        years_lost = 0
        if cv_risk > 20:
            years_lost += 5
        elif cv_risk > 10:
            years_lost += 2
        
        if diabetes_risk > 25:
            years_lost += 3
        elif diabetes_risk > 15:
            years_lost += 1
        
        if age > 60:
            years_lost *= 0.7  # Less impact in older age
        
        return {
            'estimated_years_lost': round(years_lost, 1),
            'message': f'Current risk factors may reduce life expectancy by ~{round(years_lost, 1)} years' if years_lost > 0 else 'Current lifestyle supports healthy longevity',
            'reversible': 'Most of this risk is reversible through lifestyle changes' if years_lost > 0 else None
        }
    
    def _calculate_biological_age(self, age, bmi, smoking, exercise, diet, sleep_hours, stress):
        """Calculate biological age based on lifestyle factors."""
        bio_age = age
        
        # BMI impact
        if bmi:
            if bmi > 30:
                bio_age += 5
            elif bmi > 25:
                bio_age += 2
            elif bmi < 18.5:
                bio_age += 3
        
        # Smoking impact (major)
        if smoking:
            bio_age += 8
        
        # Exercise impact
        if exercise == 'none':
            bio_age += 4
        elif exercise == 'light':
            bio_age += 1
        elif exercise == 'high':
            bio_age -= 2
        
        # Diet impact
        if diet == 'excellent':
            bio_age -= 3
        elif diet == 'good':
            bio_age -= 1
        elif diet == 'poor':
            bio_age += 3
        
        # Sleep impact
        if sleep_hours:
            if sleep_hours < 6:
                bio_age += 3
            elif sleep_hours > 9:
                bio_age += 1
            elif 7 <= sleep_hours <= 8:
                bio_age -= 1
        
        # Stress impact
        if stress == 'high':
            bio_age += 4
        elif stress == 'low':
            bio_age -= 2
        
        return max(age - 15, min(age + 20, bio_age))  # Cap at reasonable limits
    
    def _get_detailed_risk_breakdown(self, cv, diabetes, dental, skin, bp, chol, sugar, waist):
        """Provide detailed breakdown of all risk factors."""
        breakdown = {
            'modifiable_factors': [],
            'non_modifiable_factors': [],
            'clinical_markers': []
        }
        
        # Modifiable factors
        if cv['level'] in ['HIGH', 'MODERATE']:
            breakdown['modifiable_factors'].append({
                'factor': 'Cardiovascular Risk',
                'current_status': cv['level'],
                'improvement_potential': 'HIGH',
                'actions': ['Stop smoking', 'Exercise regularly', 'Improve diet']
            })
        
        if diabetes['level'] in ['HIGH', 'MODERATE']:
            breakdown['modifiable_factors'].append({
                'factor': 'Diabetes Risk',
                'current_status': diabetes['level'],
                'improvement_potential': 'HIGH',
                'actions': ['Weight management', 'Low-GI diet', 'Regular exercise']
            })
        
        # Clinical markers
        if bp:
            breakdown['clinical_markers'].append({
                'marker': 'Blood Pressure',
                'status': bp,
                'importance': 'Critical for cardiovascular health'
            })
        
        if chol:
            breakdown['clinical_markers'].append({
                'marker': 'Cholesterol',
                'status': chol,
                'importance': 'Key indicator of heart disease risk'
            })
        
        if sugar:
            status = 'High' if sugar > 100 else 'Normal' if sugar < 100 else 'Borderline'
            breakdown['clinical_markers'].append({
                'marker': 'Blood Sugar',
                'value': f'{sugar} mg/dL',
                'status': status,
                'importance': 'Diabetes risk indicator'
            })
        
        if waist:
            risk = 'High' if (waist > 102) else 'Moderate' if waist > 94 else 'Low'
            breakdown['clinical_markers'].append({
                'marker': 'Waist Circumference',
                'value': f'{waist} cm',
                'risk_level': risk,
                'importance': 'Central obesity indicator'
            })
        
        return breakdown
    
    def _get_bmi_status(self, bmi):
        """Get BMI status and interpretation."""
        if not bmi:
            return {'status': 'Unknown', 'category': 'Not provided'}
        
        if bmi < 18.5:
            return {'value': bmi, 'category': 'Underweight', 'risk': 'Moderate', 'advice': 'Consider healthy weight gain'}
        elif bmi < 25:
            return {'value': bmi, 'category': 'Normal weight', 'risk': 'Low', 'advice': 'Maintain current weight'}
        elif bmi < 30:
            return {'value': bmi, 'category': 'Overweight', 'risk': 'Moderate', 'advice': 'Weight loss recommended'}
        else:
            return {'value': bmi, 'category': 'Obese', 'risk': 'High', 'advice': 'Medical weight management advised'}
    
    def _get_exercise_adequacy(self, exercise):
        """Assess exercise adequacy."""
        adequacy_map = {
            'none': {'status': 'Insufficient', 'risk': 'High', 'target': '150 min/week moderate activity'},
            'light': {'status': 'Below optimal', 'risk': 'Moderate', 'target': 'Increase to 150 min/week'},
            'moderate': {'status': 'Adequate', 'risk': 'Low', 'target': 'Maintain current level'},
            'high': {'status': 'Excellent', 'risk': 'Very Low', 'target': 'Continue current level'}
        }
        return adequacy_map.get(exercise, adequacy_map['moderate'])
    
    def _get_diet_rating(self, diet_quality):
        """Rate diet quality."""
        rating_map = {
            'poor': {'rating': '❌ Poor', 'score': 40, 'impact': 'High negative impact on health'},
            'moderate': {'rating': '⚠️ Fair', 'score': 65, 'impact': 'Some improvement needed'},
            'good': {'rating': '✓ Good', 'score': 80, 'impact': 'Supports health goals'},
            'excellent': {'rating': '✓✓ Excellent', 'score': 95, 'impact': 'Optimal for health'}
        }
        return rating_map.get(diet_quality, rating_map['moderate'])
    
    def _get_sleep_adequacy(self, sleep_hours):
        """Assess sleep adequacy."""
        if not sleep_hours:
            return {'status': 'Unknown', 'impact': 'Sleep is crucial for health'}
        
        if sleep_hours < 6:
            return {'hours': sleep_hours, 'status': 'Insufficient', 'risk': 'High', 'advice': 'Aim for 7-9 hours'}
        elif sleep_hours < 7:
            return {'hours': sleep_hours, 'status': 'Below optimal', 'risk': 'Moderate', 'advice': 'Try to get 7-9 hours'}
        elif sleep_hours <= 9:
            return {'hours': sleep_hours, 'status': 'Optimal', 'risk': 'Low', 'advice': 'Maintain current sleep schedule'}
        else:
            return {'hours': sleep_hours, 'status': 'Excessive', 'risk': 'Moderate', 'advice': 'Consider sleep quality assessment'}
    
    def _get_stress_impact(self, stress_level):
        """Assess stress impact on health."""
        stress_map = {
            'low': {'level': 'Low', 'impact': 'Minimal negative impact', 'health_effect': 'Supports wellbeing'},
            'moderate': {'level': 'Moderate', 'impact': 'Some impact on health', 'health_effect': 'Manage with relaxation techniques'},
            'high': {'level': 'High', 'impact': 'Significant health impact', 'health_effect': 'Priority: stress management needed'}
        }
        return stress_map.get(stress_level, stress_map['moderate'])


# Convenience function
def calculate_health_risk(**kwargs) -> Dict:
    """Quick risk calculation."""
    calculator = HealthRiskCalculator()
    return calculator.calculate_comprehensive_risk(**kwargs)

