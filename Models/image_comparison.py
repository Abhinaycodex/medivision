"""
MediVision Image Comparison & Progression Analysis
=================================================

Advanced multi-image comparison system for tracking dental/skin condition changes.
Uses computer vision to detect differences and assess progression.

Features:
- Side-by-side image comparison
- Difference detection and highlighting
- Progression scoring
- Timeline visualization
- Change quantification

Author: MediVision Team
Date: November 2025
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np
from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import io
import base64


class ImageComparisonEngine:
    """
    Advanced image comparison and difference detection system.
    """
    
    def __init__(self):
        """Initialize comparison engine."""
        pass
    
    def compare_images(self,
                      image1: Image.Image,
                      image2: Image.Image,
                      timestamp1: Optional[str] = None,
                      timestamp2: Optional[str] = None,
                      analysis1: Optional[Dict] = None,
                      analysis2: Optional[Dict] = None) -> Dict:
        """
        Compare two images and detect changes.
        
        Args:
            image1: First image (earlier)
            image2: Second image (later)
            timestamp1: Timestamp of first image
            timestamp2: Timestamp of second image
            analysis1: AI analysis of first image
            analysis2: AI analysis of second image
            
        Returns:
            Comprehensive comparison analysis
        """
        # Ensure images are same size for comparison
        img1_resized, img2_resized = self._normalize_images(image1, image2)
        
        # Calculate visual differences
        visual_diff = self._calculate_visual_difference(img1_resized, img2_resized)
        
        # Generate difference heatmap
        diff_heatmap = self._create_difference_heatmap(img1_resized, img2_resized)
        
        # Analyze color changes
        color_analysis = self._analyze_color_changes(img1_resized, img2_resized)
        
        # Calculate progression score
        progression_score = self._calculate_progression_score(
            visual_diff,
            analysis1,
            analysis2
        )
        
        # Generate insights
        insights = self._generate_comparison_insights(
            visual_diff,
            color_analysis,
            analysis1,
            analysis2,
            progression_score
        )
        
        # Time-based analysis
        time_analysis = None
        if timestamp1 and timestamp2:
            time_analysis = self._analyze_time_progression(
                timestamp1,
                timestamp2,
                progression_score
            )
        
        # Side-by-side composite
        side_by_side = self._create_side_by_side(img1_resized, img2_resized, visual_diff)
        
        return {
            'comparison_timestamp': datetime.now().isoformat(),
            'visual_difference': {
                'overall_difference_percentage': visual_diff['overall_percent'],
                'difference_score': visual_diff['difference_score'],
                'changed_pixels': visual_diff['changed_pixels'],
                'similarity_score': 100 - visual_diff['overall_percent']
            },
            'color_analysis': color_analysis,
            'progression': progression_score,
            'insights': insights,
            'time_analysis': time_analysis,
            'condition_comparison': self._compare_conditions(analysis1, analysis2),
            'images': {
                'side_by_side_available': True,
                'heatmap_available': True
            },
            'recommendations': self._generate_recommendations(progression_score, insights)
        }
    
    def _normalize_images(self, img1: Image.Image, img2: Image.Image) -> Tuple[Image.Image, Image.Image]:
        """Normalize images to same size for comparison."""
        # Convert to RGB
        if img1.mode != 'RGB':
            img1 = img1.convert('RGB')
        if img2.mode != 'RGB':
            img2 = img2.convert('RGB')
        
        # Resize to common size (use larger dimensions)
        max_width = max(img1.width, img2.width)
        max_height = max(img1.height, img2.height)
        target_size = (max_width, max_height)
        
        img1_resized = img1.resize(target_size, Image.Resampling.LANCZOS)
        img2_resized = img2.resize(target_size, Image.Resampling.LANCZOS)
        
        return img1_resized, img2_resized
    
    def _calculate_visual_difference(self, img1: Image.Image, img2: Image.Image) -> Dict:
        """Calculate pixel-level differences between images."""
        # Convert to numpy arrays
        arr1 = np.array(img1, dtype=np.float32)
        arr2 = np.array(img2, dtype=np.float32)
        
        # Calculate absolute difference
        diff = np.abs(arr1 - arr2)
        
        # Calculate metrics
        mean_diff = np.mean(diff)
        max_diff = np.max(diff)
        
        # Count significantly changed pixels (threshold: 30 intensity units)
        threshold = 30
        changed_pixels = np.sum(np.any(diff > threshold, axis=2))
        total_pixels = arr1.shape[0] * arr1.shape[1]
        change_percentage = (changed_pixels / total_pixels) * 100
        
        # Normalized difference score (0-100)
        difference_score = min((mean_diff / 255) * 100, 100)
        
        return {
            'mean_difference': float(mean_diff),
            'max_difference': float(max_diff),
            'changed_pixels': int(changed_pixels),
            'total_pixels': int(total_pixels),
            'overall_percent': round(change_percentage, 2),
            'difference_score': round(difference_score, 2)
        }
    
    def _create_difference_heatmap(self, img1: Image.Image, img2: Image.Image) -> Image.Image:
        """Create a heatmap showing areas of change."""
        # Convert to numpy
        arr1 = np.array(img1, dtype=np.float32)
        arr2 = np.array(img2, dtype=np.float32)
        
        # Calculate per-pixel difference magnitude
        diff = np.sqrt(np.sum((arr1 - arr2) ** 2, axis=2))
        
        # Normalize to 0-255
        diff_normalized = (diff / diff.max() * 255).astype(np.uint8)
        
        # Create heatmap (red = more change)
        heatmap = Image.fromarray(diff_normalized, mode='L')
        
        # Apply color map (red for high diff, blue for low diff)
        heatmap = heatmap.convert('RGB')
        pixels = np.array(heatmap)
        
        # Color mapping: blue (low) -> yellow -> red (high)
        colored = np.zeros_like(arr1, dtype=np.uint8)
        intensity = pixels[:, :, 0]
        
        colored[:, :, 0] = intensity  # Red channel
        colored[:, :, 1] = 255 - intensity  # Green channel (creates yellow transition)
        colored[:, :, 2] = 255 - intensity  # Blue channel
        
        heatmap_colored = Image.fromarray(colored)
        
        # Blend with original image
        blended = Image.blend(img2, heatmap_colored, alpha=0.4)
        
        return blended
    
    def _analyze_color_changes(self, img1: Image.Image, img2: Image.Image) -> Dict:
        """Analyze color shifts between images."""
        arr1 = np.array(img1, dtype=np.float32)
        arr2 = np.array(img2, dtype=np.float32)
        
        # Calculate mean color for each channel
        mean_r1, mean_g1, mean_b1 = np.mean(arr1, axis=(0, 1))
        mean_r2, mean_g2, mean_b2 = np.mean(arr2, axis=(0, 1))
        
        # Calculate color shifts
        r_shift = mean_r2 - mean_r1
        g_shift = mean_g2 - mean_g1
        b_shift = mean_b2 - mean_b1
        
        # Overall brightness change
        brightness1 = np.mean(arr1)
        brightness2 = np.mean(arr2)
        brightness_change = brightness2 - brightness1
        
        # Interpret color changes
        interpretation = []
        if abs(r_shift) > 10:
            interpretation.append(f"Redness {'increased' if r_shift > 0 else 'decreased'}")
        if brightness_change > 15:
            interpretation.append("Image became brighter (may indicate healing or better lighting)")
        elif brightness_change < -15:
            interpretation.append("Image became darker (may indicate worsening or lighting change)")
        
        return {
            'red_shift': round(float(r_shift), 2),
            'green_shift': round(float(g_shift), 2),
            'blue_shift': round(float(b_shift), 2),
            'brightness_change': round(float(brightness_change), 2),
            'brightness_change_percent': round((brightness_change / brightness1) * 100, 2),
            'interpretation': interpretation if interpretation else ['Minimal color changes detected']
        }
    
    def _calculate_progression_score(self,
                                    visual_diff: Dict,
                                    analysis1: Optional[Dict],
                                    analysis2: Optional[Dict]) -> Dict:
        """Calculate overall progression/change score."""
        # Visual change component
        visual_score = visual_diff['difference_score']
        
        # AI analysis component
        ai_score = 0
        condition_changed = False
        severity_changed = False
        
        if analysis1 and analysis2:
            # Check if condition changed
            cond1 = analysis1.get('primary_prediction', {}).get('condition', '').lower()
            cond2 = analysis2.get('primary_prediction', {}).get('condition', '').lower()
            
            if cond1 != cond2:
                condition_changed = True
                ai_score += 30
            
            # Check confidence changes
            conf1 = analysis1.get('primary_prediction', {}).get('confidence', 0)
            conf2 = analysis2.get('primary_prediction', {}).get('confidence', 0)
            conf_change = abs(conf2 - conf1)
            ai_score += conf_change * 20
            
            # Check if moved toward/away from "healthy"
            if 'healthy' in cond2 and 'healthy' not in cond1:
                direction = 'improving'
            elif 'healthy' not in cond2 and 'healthy' in cond1:
                direction = 'worsening'
            else:
                direction = 'stable'
        else:
            direction = 'unknown'
        
        # Combined score
        overall_score = (visual_score * 0.6 + ai_score * 0.4)
        
        # Classify progression
        if overall_score < 10:
            classification = 'minimal_change'
            description = 'Minimal changes detected'
        elif overall_score < 25:
            classification = 'slight_change'
            description = 'Slight changes observed'
        elif overall_score < 50:
            classification = 'moderate_change'
            description = 'Moderate changes detected'
        else:
            classification = 'significant_change'
            description = 'Significant changes observed'
        
        return {
            'overall_score': round(overall_score, 2),
            'visual_component': round(visual_score, 2),
            'ai_component': round(ai_score, 2),
            'classification': classification,
            'description': description,
            'direction': direction,
            'condition_changed': condition_changed,
            'severity_changed': severity_changed
        }
    
    def _generate_comparison_insights(self,
                                     visual_diff: Dict,
                                     color_analysis: Dict,
                                     analysis1: Optional[Dict],
                                     analysis2: Optional[Dict],
                                     progression: Dict) -> List[str]:
        """Generate human-readable insights from comparison."""
        insights = []
        
        # Visual changes
        if visual_diff['overall_percent'] < 5:
            insights.append('✓ Images are very similar - minimal visual changes')
        elif visual_diff['overall_percent'] < 15:
            insights.append('ℹ️ Slight visual changes detected')
        elif visual_diff['overall_percent'] < 30:
            insights.append('⚠️ Moderate visual changes observed')
        else:
            insights.append('⚠️ Significant visual changes detected')
        
        # Color changes
        if color_analysis['interpretation']:
            insights.extend(color_analysis['interpretation'])
        
        # Condition progression
        if progression['direction'] == 'improving':
            insights.append('✓ Condition appears to be improving!')
        elif progression['direction'] == 'worsening':
            insights.append('⚠️ Condition may be worsening - consult healthcare provider')
        elif progression['direction'] == 'stable':
            insights.append('ℹ️ Condition appears stable')
        
        # AI analysis changes
        if analysis1 and analysis2:
            conf1 = analysis1.get('primary_prediction', {}).get('confidence', 0)
            conf2 = analysis2.get('primary_prediction', {}).get('confidence', 0)
            
            if conf2 > conf1 + 0.1:
                insights.append('ℹ️ AI confidence increased - clearer diagnosis possible')
            elif conf2 < conf1 - 0.1:
                insights.append('ℹ️ AI confidence decreased - may need professional evaluation')
        
        return insights
    
    def _compare_conditions(self, analysis1: Optional[Dict], analysis2: Optional[Dict]) -> Optional[Dict]:
        """Compare AI analysis results between images."""
        if not analysis1 or not analysis2:
            return None
        
        cond1 = analysis1.get('primary_prediction', {}).get('condition', 'Unknown')
        cond2 = analysis2.get('primary_prediction', {}).get('condition', 'Unknown')
        conf1 = analysis1.get('primary_prediction', {}).get('confidence', 0)
        conf2 = analysis2.get('primary_prediction', {}).get('confidence', 0)
        
        return {
            'previous_condition': cond1,
            'current_condition': cond2,
            'condition_changed': cond1 != cond2,
            'previous_confidence': round(conf1 * 100, 1),
            'current_confidence': round(conf2 * 100, 1),
            'confidence_change': round((conf2 - conf1) * 100, 1),
            'assessment': self._assess_condition_change(cond1, cond2, conf1, conf2)
        }
    
    def _assess_condition_change(self, cond1: str, cond2: str, conf1: float, conf2: float) -> str:
        """Assess the significance of condition change."""
        if cond1 == cond2:
            if abs(conf2 - conf1) < 0.05:
                return 'Condition stable with consistent confidence'
            else:
                return f'Same condition but confidence {"increased" if conf2 > conf1 else "decreased"}'
        else:
            if 'healthy' in cond2.lower():
                return '✓ Positive change - condition improved to healthy'
            elif 'healthy' in cond1.lower():
                return '⚠️ New issue detected - was healthy, now showing condition'
            else:
                return '⚠️ Condition changed - requires professional evaluation'
    
    def _analyze_time_progression(self,
                                 timestamp1: str,
                                 timestamp2: str,
                                 progression: Dict) -> Dict:
        """Analyze changes over time."""
        try:
            t1 = datetime.fromisoformat(timestamp1)
            t2 = datetime.fromisoformat(timestamp2)
            time_diff = t2 - t1
            days = time_diff.days
            hours = time_diff.seconds // 3600
            
            # Calculate rate of change
            if days > 0:
                change_per_day = progression['overall_score'] / days
            else:
                change_per_day = progression['overall_score']
            
            # Assess rate
            if change_per_day < 1:
                rate_assessment = 'Slow progression'
            elif change_per_day < 3:
                rate_assessment = 'Moderate progression'
            else:
                rate_assessment = 'Rapid progression'
            
            return {
                'time_between_images': f'{days} days, {hours} hours',
                'days': days,
                'hours': hours,
                'change_per_day': round(change_per_day, 2),
                'rate_assessment': rate_assessment,
                'recommendation': self._time_based_recommendation(days, change_per_day, progression['direction'])
            }
        except Exception as e:
            return {
                'error': 'Could not analyze time progression',
                'details': str(e)
            }
    
    def _time_based_recommendation(self, days: int, change_rate: float, direction: str) -> str:
        """Generate time-based recommendation."""
        if days < 1:
            return 'Images taken very recently - continue monitoring'
        elif days < 7:
            if change_rate > 5 and direction == 'worsening':
                return '⚠️ Rapid worsening in short time - seek medical attention soon'
            else:
                return 'Short-term changes detected - continue monitoring'
        elif days < 30:
            if direction == 'worsening':
                return '⚠️ Worsening over weeks - schedule appointment'
            elif direction == 'improving':
                return '✓ Improvement over weeks - treatment may be working'
            else:
                return 'Monitor progression and schedule routine follow-up'
        else:
            if change_rate > 1:
                return 'Notable long-term changes - schedule evaluation'
            else:
                return 'Long-term monitoring successful - continue current care'
    
    def _generate_recommendations(self, progression: Dict, insights: List[str]) -> List[str]:
        """Generate actionable recommendations based on comparison."""
        recommendations = []
        
        if progression['direction'] == 'worsening':
            recommendations.append('⚠️ Schedule appointment with healthcare provider')
            recommendations.append('📸 Continue documenting with photos')
            recommendations.append('📝 Note any symptoms or changes')
        elif progression['direction'] == 'improving':
            recommendations.append('✓ Continue current treatment plan')
            recommendations.append('📸 Keep documenting progress')
            recommendations.append('👍 Maintain good care habits')
        else:
            recommendations.append('👁️ Continue monitoring for changes')
            recommendations.append('📸 Take regular comparison photos')
            recommendations.append('📅 Schedule routine check-up')
        
        if progression['classification'] == 'significant_change':
            recommendations.insert(0, '🚨 Significant changes detected - professional evaluation recommended')
        
        return recommendations
    
    def _create_side_by_side(self,
                            img1: Image.Image,
                            img2: Image.Image,
                            visual_diff: Dict) -> Image.Image:
        """Create side-by-side comparison image."""
        # Create new image with space for both
        total_width = img1.width * 2 + 20  # 20px gap
        height = img1.height + 60  # Extra space for labels
        
        comparison = Image.new('RGB', (total_width, height), color='white')
        
        # Paste images
        comparison.paste(img1, (0, 30))
        comparison.paste(img2, (img1.width + 20, 30))
        
        # Add labels
        draw = ImageDraw.Draw(comparison)
        
        # Try to use a font, fallback to default
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
        except:
            font = ImageFont.load_default()
        
        # Labels
        draw.text((img1.width // 2 - 50, 5), "BEFORE", fill='black', font=font)
        draw.text((img1.width + 20 + img2.width // 2 - 50, 5), "AFTER", fill='black', font=font)
        
        # Difference indicator
        diff_text = f"Difference: {visual_diff['overall_percent']:.1f}%"
        draw.text((total_width // 2 - 80, height - 25), diff_text, fill='red', font=font)
        
        return comparison
    
    def batch_compare(self, images: List[Image.Image], timestamps: List[str] = None) -> Dict:
        """
        Compare multiple images to track progression over time.
        
        Args:
            images: List of images in chronological order
            timestamps: Optional timestamps for each image
            
        Returns:
            Comprehensive progression analysis
        """
        if len(images) < 2:
            return {
                'error': 'Need at least 2 images for comparison',
                'images_provided': len(images)
            }
        
        comparisons = []
        progression_scores = []
        
        # Compare consecutive pairs
        for i in range(len(images) - 1):
            img1 = images[i]
            img2 = images[i + 1]
            
            ts1 = timestamps[i] if timestamps and len(timestamps) > i else None
            ts2 = timestamps[i + 1] if timestamps and len(timestamps) > i + 1 else None
            
            comparison = self.compare_images(img1, img2, ts1, ts2)
            comparisons.append(comparison)
            progression_scores.append(comparison['progression']['overall_score'])
        
        # Analyze overall trend
        trend = self._analyze_trend(progression_scores)
        
        return {
            'total_images': len(images),
            'total_comparisons': len(comparisons),
            'comparisons': comparisons,
            'progression_scores': progression_scores,
            'trend_analysis': trend,
            'summary': self._generate_batch_summary(comparisons, trend)
        }
    
    def _analyze_trend(self, scores: List[float]) -> Dict:
        """Analyze overall trend from progression scores."""
        if len(scores) < 2:
            return {'trend': 'insufficient_data'}
        
        # Calculate slope
        x = list(range(len(scores)))
        slope = np.polyfit(x, scores, 1)[0]
        
        # Classify trend
        if slope > 2:
            trend = 'rapid_deterioration'
            description = 'Condition rapidly worsening over time'
        elif slope > 0.5:
            trend = 'gradual_deterioration'
            description = 'Condition gradually worsening'
        elif slope > -0.5:
            trend = 'stable'
            description = 'Condition relatively stable'
        elif slope > -2:
            trend = 'gradual_improvement'
            description = 'Condition gradually improving'
        else:
            trend = 'rapid_improvement'
            description = 'Condition rapidly improving'
        
        return {
            'trend': trend,
            'description': description,
            'slope': round(float(slope), 3),
            'average_change': round(float(np.mean(scores)), 2),
            'max_change': round(float(np.max(scores)), 2),
            'min_change': round(float(np.min(scores)), 2)
        }
    
    def _generate_batch_summary(self, comparisons: List[Dict], trend: Dict) -> str:
        """Generate summary of batch comparison."""
        num_comparisons = len(comparisons)
        trend_desc = trend.get('description', 'Unknown trend')
        
        significant_changes = sum(1 for c in comparisons 
                                 if c['progression']['classification'] == 'significant_change')
        
        summary = f"Analyzed {num_comparisons} image pair(s). {trend_desc}. "
        
        if significant_changes > 0:
            summary += f"{significant_changes} significant change(s) detected. "
            summary += "Professional evaluation recommended."
        else:
            summary += "Changes within normal range."
        
        return summary


# Convenience function
def compare_images(img1: Image.Image, img2: Image.Image, **kwargs) -> Dict:
    """Compare two images."""
    engine = ImageComparisonEngine()
    return engine.compare_images(img1, img2, **kwargs)

