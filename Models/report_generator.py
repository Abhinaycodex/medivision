"""
MediVision Professional Report Generator
========================================

Generates comprehensive PDF and text reports for medical analysis results.
Includes charts, visualizations, and professional formatting.

Features:
- PDF report generation
- HTML email reports
- Charts and graphs
- Professional medical formatting
- Timeline visualizations

Author: MediVision Team
Date: November 2025
"""

from typing import Dict, List, Optional
from datetime import datetime
import json


class ReportGenerator:
    """
    Professional medical report generation system.
    """
    
    def __init__(self):
        """Initialize report generator."""
        pass
    
    def generate_comprehensive_report(self,
                                     analysis: Dict,
                                     patient_info: Optional[Dict] = None,
                                     format: str = 'text',
                                     include_charts: bool = True) -> str:
        """
        Generate comprehensive medical report.
        
        Args:
            analysis: Analysis results from AI model
            patient_info: Optional patient information
            format: 'text', 'html', or 'markdown'
            include_charts: Whether to include chart data
            
        Returns:
            Formatted report string
        """
        if format == 'html':
            return self._generate_html_report(analysis, patient_info, include_charts)
        elif format == 'markdown':
            return self._generate_markdown_report(analysis, patient_info, include_charts)
        else:
            return self._generate_text_report(analysis, patient_info, include_charts)
    
    def _generate_html_report(self, analysis: Dict, patient_info: Optional[Dict], include_charts: bool) -> str:
        """Generate HTML formatted report for email."""
        report = []
        
        # HTML Header
        report.append("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MediVision Medical Analysis Report</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .header {
            border-bottom: 3px solid #3b82f6;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }
        .header h1 {
            color: #3b82f6;
            margin: 0;
        }
        .section {
            margin-bottom: 30px;
        }
        .section h2 {
            color: #1e40af;
            border-left: 4px solid #3b82f6;
            padding-left: 15px;
            margin-bottom: 15px;
        }
        .diagnosis-box {
            background-color: #dbeafe;
            border-left: 5px solid #3b82f6;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
        }
        .warning-box {
            background-color: #fef3c7;
            border-left: 5px solid #f59e0b;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
        }
        .emergency-box {
            background-color: #fee2e2;
            border-left: 5px solid #ef4444;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
        }
        .metric {
            display: inline-block;
            background-color: #f3f4f6;
            padding: 10px 20px;
            margin: 5px;
            border-radius: 5px;
            border: 1px solid #e5e7eb;
        }
        .metric-label {
            font-size: 0.9em;
            color: #6b7280;
        }
        .metric-value {
            font-size: 1.3em;
            font-weight: bold;
            color: #1f2937;
        }
        .progress-bar {
            width: 100%;
            height: 30px;
            background-color: #e5e7eb;
            border-radius: 15px;
            overflow: hidden;
            margin: 10px 0;
        }
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #3b82f6, #2563eb);
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }
        th, td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #e5e7eb;
        }
        th {
            background-color: #f3f4f6;
            font-weight: bold;
            color: #1f2937;
        }
        .footer {
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid #e5e7eb;
            text-align: center;
            color: #6b7280;
            font-size: 0.9em;
        }
        ul {
            list-style-type: none;
            padding-left: 0;
        }
        ul li:before {
            content: "✓ ";
            color: #10b981;
            font-weight: bold;
            margin-right: 8px;
        }
        .recommendation-item {
            background-color: #f0fdf4;
            padding: 10px;
            margin: 5px 0;
            border-radius: 5px;
            border-left: 3px solid #10b981;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 MediVision Medical Analysis Report</h1>
            <p><strong>Report Generated:</strong> {timestamp}</p>
            {patient_info_html}
        </div>
""".format(
            timestamp=datetime.now().strftime("%B %d, %Y at %I:%M %p"),
            patient_info_html=self._format_patient_info_html(patient_info) if patient_info else ""
        ))
        
        # Primary Diagnosis
        primary = analysis.get('primary_prediction', {})
        condition = primary.get('condition', 'Unknown')
        confidence = primary.get('confidence', 0) * 100
        is_high_risk = primary.get('is_high_risk', False)
        
        box_class = 'emergency-box' if is_high_risk else 'diagnosis-box'
        report.append(f"""
        <div class="{box_class}">
            <h2>🔍 Primary Diagnosis</h2>
            <h3>{condition}</h3>
            <div class="progress-bar">
                <div class="progress-fill" style="width: {confidence}%;">
                    {confidence:.1f}% Confidence
                </div>
            </div>
            <p><strong>Severity:</strong> {primary.get('severity', 'Unknown')}</p>
            {('<p><strong>⚠️ HIGH PRIORITY:</strong> This condition requires prompt medical attention.</p>' if is_high_risk else '')}
        </div>
        """)
        
        # Key Metrics
        report.append("""
        <div class="section">
            <h2>📊 Key Metrics</h2>
        """)
        
        # Image Quality
        quality = analysis.get('image_quality', {})
        if quality:
            report.append(f"""
            <div class="metric">
                <div class="metric-label">Image Quality</div>
                <div class="metric-value">{quality.get('rating', 'N/A')}</div>
            </div>
            """)
        
        # Risk Assessment
        risk = analysis.get('risk_assessment', {})
        if risk:
            report.append(f"""
            <div class="metric">
                <div class="metric-label">Risk Level</div>
                <div class="metric-value" style="color: {risk.get('urgency_color', '#3b82f6')};">{risk.get('risk_level', 'N/A')}</div>
            </div>
            <div class="metric">
                <div class="metric-label">Risk Score</div>
                <div class="metric-value">{risk.get('risk_score', 0)}/100</div>
            </div>
            """)
        
        report.append("</div>")
        
        # Differential Diagnoses
        all_predictions = analysis.get('all_predictions', [])
        if len(all_predictions) > 1:
            report.append("""
            <div class="section">
                <h2>🔬 Differential Diagnoses</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Rank</th>
                            <th>Condition</th>
                            <th>Confidence</th>
                            <th>Likelihood</th>
                        </tr>
                    </thead>
                    <tbody>
            """)
            
            for pred in all_predictions[:5]:
                report.append(f"""
                        <tr>
                            <td>#{pred.get('rank', '-')}</td>
                            <td>{pred.get('condition', 'Unknown')}</td>
                            <td>
                                <div class="progress-bar" style="height: 20px;">
                                    <div class="progress-fill" style="width: {pred.get('confidence', 0) * 100}%;">
                                        {pred.get('confidence_percent', 'N/A')}
                                    </div>
                                </div>
                            </td>
                            <td>{pred.get('likelihood', 'Unknown')}</td>
                        </tr>
                """)
            
            report.append("""
                    </tbody>
                </table>
            </div>
            """)
        
        # Recommendations
        recommendations = analysis.get('recommendations', {})
        if recommendations:
            report.append("""
            <div class="section">
                <h2>💊 Recommendations</h2>
            """)
            
            if 'immediate_actions' in recommendations:
                report.append("<h3>Immediate Actions:</h3><ul>")
                for action in recommendations['immediate_actions'][:5]:
                    report.append(f'<li class="recommendation-item">{action}</li>')
                report.append("</ul>")
            
            if 'when_to_see_doctor' in recommendations:
                report.append("<h3>When to See a Doctor:</h3><ul>")
                for item in recommendations['when_to_see_doctor'][:3]:
                    report.append(f'<li class="recommendation-item">{item}</li>')
                report.append("</ul>")
            
            report.append("</div>")
        
        # Treatment Timeline
        timeline = analysis.get('treatment_timeline', {})
        if timeline and timeline.get('timeline'):
            report.append("""
            <div class="section">
                <h2>📅 Treatment Timeline</h2>
            """)
            
            for period, actions in timeline['timeline'].items():
                report.append(f"<h3>{period.replace('_', ' ').title()}</h3><ul>")
                for action in actions:
                    report.append(f"<li>{action}</li>")
                report.append("</ul>")
            
            if timeline.get('next_appointment'):
                report.append(f"""
                <div class="warning-box">
                    <strong>⏰ Next Appointment:</strong> {timeline['next_appointment']}
                </div>
                """)
            
            report.append("</div>")
        
        # Model Information
        model_info = analysis.get('model_info', {})
        if model_info:
            report.append(f"""
            <div class="section">
                <h2>🤖 AI Model Information</h2>
                <p><strong>Model:</strong> {model_info.get('name', 'Unknown')}</p>
                <p><strong>Architecture:</strong> {model_info.get('architecture', 'Unknown')}</p>
                <p><strong>Accuracy:</strong> {model_info.get('accuracy', 'N/A')}</p>
                <p><strong>Precision:</strong> {model_info.get('precision', 'N/A')}</p>
                <p><strong>Recall:</strong> {model_info.get('recall', 'N/A')}</p>
            </div>
            """)
        
        # Footer
        report.append("""
        <div class="footer">
            <p><strong>⚠️ IMPORTANT MEDICAL DISCLAIMER</strong></p>
            <p>This report is generated by an AI system and is for informational purposes only. 
            It does NOT constitute medical advice, diagnosis, or treatment. Always consult with 
            qualified healthcare professionals for proper medical evaluation and treatment decisions.</p>
            <p>Generated by MediVision AI - Advanced Medical Image Analysis</p>
            <p>© 2025 MediVision. All rights reserved.</p>
        </div>
    </div>
</body>
</html>
        """)
        
        return '\n'.join(report)
    
    def _generate_text_report(self, analysis: Dict, patient_info: Optional[Dict], include_charts: bool) -> str:
        """Generate plain text report."""
        report = []
        
        # Header
        report.append("=" * 80)
        report.append("MediVision MEDICAL ANALYSIS REPORT")
        report.append("=" * 80)
        report.append(f"\nReport Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        
        if patient_info:
            report.append("\nPATIENT INFORMATION:")
            report.append("-" * 80)
            for key, value in patient_info.items():
                report.append(f"{key.replace('_', ' ').title()}: {value}")
        
        # Primary Diagnosis
        report.append("\n" + "=" * 80)
        report.append("PRIMARY DIAGNOSIS")
        report.append("=" * 80)
        
        primary = analysis.get('primary_prediction', {})
        report.append(f"\nCondition: {primary.get('condition', 'Unknown')}")
        report.append(f"Confidence: {primary.get('confidence', 0) * 100:.1f}%")
        report.append(f"Severity: {primary.get('severity', 'Unknown')}")
        
        if primary.get('is_high_risk'):
            report.append("\n⚠️  HIGH PRIORITY: This condition requires prompt medical attention!")
        
        # Confidence Visualization
        confidence = primary.get('confidence', 0)
        conf_viz = analysis.get('confidence_visualization', {})
        if conf_viz:
            report.append(f"\nConfidence Level: {conf_viz.get('confidence_level', 'Unknown')}")
            report.append(f"Visual: {conf_viz.get('visual_bar', '')}")
            report.append(f"Interpretation: {conf_viz.get('interpretation', '')}")
        
        # Risk Assessment
        risk = analysis.get('risk_assessment', {})
        if risk:
            report.append("\n" + "=" * 80)
            report.append("RISK ASSESSMENT")
            report.append("=" * 80)
            report.append(f"\nRisk Level: {risk.get('risk_level', 'Unknown')}")
            report.append(f"Risk Score: {risk.get('risk_score', 0)}/100")
            report.append(f"Recommended Action: {risk.get('recommended_action', 'N/A')}")
            
            if risk.get('risk_factors'):
                report.append("\nRisk Factors:")
                for factor in risk['risk_factors']:
                    report.append(f"  • {factor}")
        
        # All Predictions
        all_predictions = analysis.get('all_predictions', [])
        if len(all_predictions) > 1:
            report.append("\n" + "=" * 80)
            report.append("DIFFERENTIAL DIAGNOSES")
            report.append("=" * 80)
            
            for pred in all_predictions[:5]:
                report.append(f"\n{pred.get('rank', '-')}. {pred.get('condition', 'Unknown')}")
                report.append(f"   Confidence: {pred.get('confidence_percent', 'N/A')}")
                report.append(f"   {pred.get('confidence_bar', '')}")
                report.append(f"   Likelihood: {pred.get('likelihood', 'Unknown')}")
        
        # Image Quality
        quality = analysis.get('image_quality', {})
        if quality:
            report.append("\n" + "=" * 80)
            report.append("IMAGE QUALITY ASSESSMENT")
            report.append("=" * 80)
            report.append(f"\nOverall Quality: {quality.get('rating', 'Unknown')}")
            report.append(f"Quality Score: {quality.get('overall_score', 0):.2f}")
            report.append(f"Brightness: {quality.get('brightness', 0):.2f}")
            report.append(f"Sharpness: {quality.get('sharpness', 0):.2f}")
            report.append(f"Contrast: {quality.get('contrast', 0):.2f}")
            
            if quality.get('recommendations'):
                report.append("\nImage Quality Recommendations:")
                for rec in quality['recommendations']:
                    report.append(f"  • {rec}")
        
        # Recommendations
        recommendations = analysis.get('recommendations', {})
        if recommendations:
            report.append("\n" + "=" * 80)
            report.append("MEDICAL RECOMMENDATIONS")
            report.append("=" * 80)
            
            if 'immediate_actions' in recommendations:
                report.append("\nImmediate Actions:")
                for i, action in enumerate(recommendations['immediate_actions'][:5], 1):
                    report.append(f"  {i}. {action}")
            
            if 'home_remedies' in recommendations:
                report.append("\nHome Care:")
                for i, remedy in enumerate(recommendations['home_remedies'][:5], 1):
                    report.append(f"  {i}. {remedy}")
            
            if 'when_to_see_doctor' in recommendations:
                report.append("\nWhen to See a Doctor:")
                for i, item in enumerate(recommendations['when_to_see_doctor'][:3], 1):
                    report.append(f"  {i}. {item}")
        
        # Educational Content
        edu_content = analysis.get('educational_content', {})
        if edu_content:
            report.append("\n" + "=" * 80)
            report.append("EDUCATIONAL INFORMATION")
            report.append("=" * 80)
            report.append(f"\nCommon Name: {edu_content.get('common_name', 'N/A')}")
            report.append(f"Prevalence: {edu_content.get('prevalence', 'N/A')}")
            
            if edu_content.get('causes'):
                report.append("\nCauses:")
                for cause in edu_content['causes']:
                    report.append(f"  • {cause}")
            
            if edu_content.get('interesting_facts'):
                report.append("\nInteresting Facts:")
                for fact in edu_content['interesting_facts']:
                    report.append(f"  • {fact}")
        
        # Treatment Timeline
        timeline = analysis.get('treatment_timeline', {})
        if timeline and timeline.get('timeline'):
            report.append("\n" + "=" * 80)
            report.append("TREATMENT TIMELINE")
            report.append("=" * 80)
            
            for period, actions in timeline['timeline'].items():
                report.append(f"\n{period.replace('_', ' ').upper()}:")
                for action in actions:
                    report.append(f"  • {action}")
            
            if timeline.get('next_appointment'):
                report.append(f"\n⏰ Next Appointment: {timeline['next_appointment']}")
            if timeline.get('monitoring_frequency'):
                report.append(f"📋 Monitoring Frequency: {timeline['monitoring_frequency']}")
        
        # Model Information
        model_info = analysis.get('model_info', {})
        if model_info:
            report.append("\n" + "=" * 80)
            report.append("AI MODEL INFORMATION")
            report.append("=" * 80)
            report.append(f"\nModel Name: {model_info.get('name', 'Unknown')}")
            report.append(f"Architecture: {model_info.get('architecture', 'Unknown')}")
            report.append(f"Model ID: {model_info.get('model', 'Unknown')}")
            report.append(f"Training Dataset: {model_info.get('training_dataset', 'Unknown')}")
            report.append(f"\nPerformance Metrics:")
            report.append(f"  Accuracy: {model_info.get('accuracy', 'N/A')}")
            report.append(f"  Precision: {model_info.get('precision', 'N/A')}")
            report.append(f"  Recall: {model_info.get('recall', 'N/A')}")
        
        # Disclaimer
        report.append("\n" + "=" * 80)
        report.append("IMPORTANT MEDICAL DISCLAIMER")
        report.append("=" * 80)
        report.append("\nThis report is generated by an AI system and is for informational")
        report.append("purposes only. It does NOT constitute medical advice, diagnosis, or")
        report.append("treatment. Always consult with qualified healthcare professionals for")
        report.append("proper medical evaluation and treatment decisions.")
        report.append("\nGenerated by MediVision AI - Advanced Medical Image Analysis")
        report.append("© 2025 MediVision. All rights reserved.")
        report.append("=" * 80)
        
        return '\n'.join(report)
    
    def _generate_markdown_report(self, analysis: Dict, patient_info: Optional[Dict], include_charts: bool) -> str:
        """Generate Markdown formatted report."""
        report = []
        
        # Header
        report.append("# 🏥 MediVision Medical Analysis Report\n")
        report.append(f"**Report Generated:** {datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n")
        
        if patient_info:
            report.append("## 👤 Patient Information\n")
            for key, value in patient_info.items():
                report.append(f"- **{key.replace('_', ' ').title()}:** {value}")
            report.append("\n")
        
        # Primary Diagnosis
        report.append("## 🔍 Primary Diagnosis\n")
        primary = analysis.get('primary_prediction', {})
        report.append(f"### {primary.get('condition', 'Unknown')}\n")
        report.append(f"- **Confidence:** {primary.get('confidence', 0) * 100:.1f}%")
        report.append(f"- **Severity:** {primary.get('severity', 'Unknown')}")
        
        if primary.get('is_high_risk'):
            report.append("\n> ⚠️ **HIGH PRIORITY:** This condition requires prompt medical attention!\n")
        
        # Risk Assessment
        risk = analysis.get('risk_assessment', {})
        if risk:
            report.append("\n## 📊 Risk Assessment\n")
            report.append(f"- **Risk Level:** {risk.get('risk_level', 'Unknown')}")
            report.append(f"- **Risk Score:** {risk.get('risk_score', 0)}/100")
            report.append(f"- **Recommended Action:** {risk.get('recommended_action', 'N/A')}\n")
        
        # All Predictions
        all_predictions = analysis.get('all_predictions', [])
        if len(all_predictions) > 1:
            report.append("\n## 🔬 Differential Diagnoses\n")
            report.append("| Rank | Condition | Confidence | Likelihood |")
            report.append("|------|-----------|------------|------------|")
            for pred in all_predictions[:5]:
                report.append(f"| #{pred.get('rank', '-')} | {pred.get('condition', 'Unknown')} | {pred.get('confidence_percent', 'N/A')} | {pred.get('likelihood', 'Unknown')} |")
            report.append("\n")
        
        # Recommendations
        recommendations = analysis.get('recommendations', {})
        if recommendations:
            report.append("\n## 💊 Recommendations\n")
            
            if 'immediate_actions' in recommendations:
                report.append("### Immediate Actions\n")
                for action in recommendations['immediate_actions'][:5]:
                    report.append(f"- {action}")
                report.append("\n")
        
        # Disclaimer
        report.append("\n---\n")
        report.append("## ⚠️ Important Medical Disclaimer\n")
        report.append("This report is generated by an AI system and is for informational purposes only. ")
        report.append("It does NOT constitute medical advice, diagnosis, or treatment. Always consult with ")
        report.append("qualified healthcare professionals for proper medical evaluation and treatment decisions.\n")
        report.append("\n*Generated by MediVision AI - Advanced Medical Image Analysis*")
        
        return '\n'.join(report)
    
    def _format_patient_info_html(self, patient_info: Dict) -> str:
        """Format patient information for HTML."""
        if not patient_info:
            return ""
        
        html = "<div style='background-color: #f3f4f6; padding: 15px; border-radius: 5px; margin-top: 15px;'>"
        html += "<h3 style='margin-top: 0;'>Patient Information</h3>"
        
        for key, value in patient_info.items():
            html += f"<p><strong>{key.replace('_', ' ').title()}:</strong> {value}</p>"
        
        html += "</div>"
        return html
    
    def generate_email_subject(self, analysis: Dict) -> str:
        """Generate email subject line."""
        condition = analysis.get('primary_prediction', {}).get('condition', 'Analysis')
        confidence = analysis.get('primary_prediction', {}).get('confidence', 0) * 100
        
        return f"MediVision Analysis Results: {condition} ({confidence:.0f}% confidence)"
    
    def generate_comparison_report(self, comparison_data: Dict, format: str = 'text') -> str:
        """Generate report for image comparison."""
        if format == 'html':
            return self._generate_comparison_html(comparison_data)
        else:
            return self._generate_comparison_text(comparison_data)
    
    def _generate_comparison_text(self, comparison: Dict) -> str:
        """Generate text report for comparison."""
        report = []
        
        report.append("=" * 80)
        report.append("MediVision IMAGE COMPARISON REPORT")
        report.append("=" * 80)
        report.append(f"\nReport Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        
        # Visual Difference
        visual_diff = comparison.get('visual_difference', {})
        report.append("\n" + "=" * 80)
        report.append("VISUAL CHANGES")
        report.append("=" * 80)
        report.append(f"\nOverall Difference: {visual_diff.get('overall_difference_percentage', 0):.2f}%")
        report.append(f"Similarity Score: {visual_diff.get('similarity_score', 0):.2f}%")
        report.append(f"Changed Pixels: {visual_diff.get('changed_pixels', 0):,}")
        
        # Progression
        progression = comparison.get('progression', {})
        if progression:
            report.append("\n" + "=" * 80)
            report.append("PROGRESSION ANALYSIS")
            report.append("=" * 80)
            report.append(f"\nProgression Score: {progression.get('overall_score', 0):.2f}/100")
            report.append(f"Classification: {progression.get('classification', 'Unknown').replace('_', ' ').title()}")
            report.append(f"Direction: {progression.get('direction', 'Unknown').upper()}")
            report.append(f"Description: {progression.get('description', 'N/A')}")
        
        # Insights
        insights = comparison.get('insights', [])
        if insights:
            report.append("\n" + "=" * 80)
            report.append("KEY INSIGHTS")
            report.append("=" * 80)
            for insight in insights:
                report.append(f"\n• {insight}")
        
        # Recommendations
        recommendations = comparison.get('recommendations', [])
        if recommendations:
            report.append("\n" + "=" * 80)
            report.append("RECOMMENDATIONS")
            report.append("=" * 80)
            for rec in recommendations:
                report.append(f"\n• {rec}")
        
        report.append("\n" + "=" * 80)
        
        return '\n'.join(report)
    
    def _generate_comparison_html(self, comparison: Dict) -> str:
        """Generate HTML report for comparison."""
        # Simplified version - similar structure to main HTML report
        return f"""
<html>
<body style="font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px;">
    <h1>Image Comparison Report</h1>
    <p><strong>Generated:</strong> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
    
    <h2>Visual Changes</h2>
    <p>Overall Difference: {comparison.get('visual_difference', {}).get('overall_difference_percentage', 0):.2f}%</p>
    
    <h2>Progression</h2>
    <p>Direction: {comparison.get('progression', {}).get('direction', 'Unknown').upper()}</p>
    
    <h2>Insights</h2>
    <ul>
        {''.join([f'<li>{insight}</li>' for insight in comparison.get('insights', [])])}
    </ul>
</body>
</html>
        """


# Convenience function
def generate_report(analysis: Dict, **kwargs) -> str:
    """Generate medical report."""
    generator = ReportGenerator()
    return generator.generate_comprehensive_report(analysis, **kwargs)

