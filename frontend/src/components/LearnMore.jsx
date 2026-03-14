import React from 'react';

function LearnMore({ onNavigate }) {
  return (
    <div className="min-h-screen bg-gradient-to-br from-[#2c7a7b] via-[#319795] to-[#38b2ac] py-20 px-8">
      <div className="max-w-4xl mx-auto">
        {/* Back Button */}
        <button 
          onClick={() => onNavigate('diagnosis')}
          className="mb-8 flex items-center gap-2 text-white/90 hover:text-white transition-colors group"
        >
          <svg className="w-5 h-5 group-hover:-translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
          </svg>
          <span className="font-inter text-sm">Back to Home</span>
        </button>

        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="font-montserrat font-black text-5xl text-white mb-4">
            How MediVision Works
          </h1>
          <p className="font-inter text-xl text-white/90">
            Understanding AI-Powered Health Analysis
          </p>
        </div>

        {/* Content Cards */}
        <div className="space-y-6">
          {/* AI Analysis Card */}
          <div className="bg-white/10 backdrop-blur-lg rounded-3xl p-8 border border-white/20">
            <div className="flex items-start gap-4">
              <div className="w-12 h-12 bg-teal-500 rounded-full flex items-center justify-center flex-shrink-0">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                </svg>
              </div>
              <div>
                <h2 className="font-poppins font-bold text-2xl text-white mb-3">
                  AI-Powered Image Analysis
                </h2>
                <p className="font-inter text-white/90 leading-relaxed">
                  MediVision uses advanced artificial intelligence and machine learning algorithms to analyze images of your skin, teeth, or hair. Our AI system has been trained on thousands of medical images to identify patterns, anomalies, and potential health indicators. When you upload an image, the AI processes it through multiple layers of analysis, examining color, texture, patterns, and other visual characteristics to provide insights.
                </p>
              </div>
            </div>
          </div>

          {/* How It Works Card */}
          <div className="bg-white/10 backdrop-blur-lg rounded-3xl p-8 border border-white/20">
            <div className="flex items-start gap-4">
              <div className="w-12 h-12 bg-cyan-500 rounded-full flex items-center justify-center flex-shrink-0">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
              </div>
              <div>
                <h2 className="font-poppins font-bold text-2xl text-white mb-3">
                  The Analysis Process
                </h2>
                <div className="space-y-3">
                  <div className="flex gap-3">
                    <span className="font-montserrat font-bold text-teal-300">1.</span>
                    <p className="font-inter text-white/90">
                      <span className="font-semibold">Image Upload:</span> You provide a clear, high-resolution image of the area you want analyzed
                    </p>
                  </div>
                  <div className="flex gap-3">
                    <span className="font-montserrat font-bold text-teal-300">2.</span>
                    <p className="font-inter text-white/90">
                      <span className="font-semibold">AI Processing:</span> Our algorithms examine the image for patterns and characteristics
                    </p>
                  </div>
                  <div className="flex gap-3">
                    <span className="font-montserrat font-bold text-teal-300">3.</span>
                    <p className="font-inter text-white/90">
                      <span className="font-semibold">Analysis Report:</span> The AI generates insights based on its findings with a confidence score
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Important Disclaimer Card */}
          <div className="bg-amber-500/20 backdrop-blur-lg rounded-3xl p-8 border-2 border-amber-400/50">
            <div className="flex items-start gap-4">
              <div className="w-12 h-12 bg-amber-500 rounded-full flex items-center justify-center flex-shrink-0">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
              <div>
                <h2 className="font-poppins font-bold text-2xl text-white mb-3">
                  ⚠️ Important: Not a Medical Diagnosis
                </h2>
                <p className="font-inter text-white/95 leading-relaxed mb-4">
                  <strong>MediVision is NOT a substitute for professional medical advice, diagnosis, or treatment.</strong> The AI-generated analysis is for informational and educational purposes only. It should not be used to make medical decisions or as a replacement for consulting with qualified healthcare professionals.
                </p>
                <p className="font-inter text-white/95 leading-relaxed mb-4">
                  <strong>Always consult a licensed doctor, dermatologist, dentist, or trichologist</strong> for any health concerns. They can provide proper examination, accurate diagnosis, and appropriate treatment plans based on your complete medical history and physical examination.
                </p>
                <p className="font-inter text-white/95 leading-relaxed">
                  Use MediVision as a preliminary screening tool to help you understand when you might need to seek professional medical attention, but never delay or avoid seeing a healthcare provider based on our AI analysis.
                </p>
              </div>
            </div>
          </div>

          {/* Accuracy Card */}
          <div className="bg-white/10 backdrop-blur-lg rounded-3xl p-8 border border-white/20">
            <div className="flex items-start gap-4">
              <div className="w-12 h-12 bg-emerald-500 rounded-full flex items-center justify-center flex-shrink-0">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
              </div>
              <div>
                <h2 className="font-poppins font-bold text-2xl text-white mb-3">
                  Understanding AI Accuracy
                </h2>
                <p className="font-inter text-white/90 leading-relaxed">
                  While our AI technology is sophisticated, it has limitations. Accuracy can be affected by image quality, lighting conditions, camera resolution, and many other factors. The confidence score provided indicates how certain the AI is about its analysis, but even high confidence scores should be verified by medical professionals. AI can miss subtle signs that a trained healthcare provider would notice during an in-person examination.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* CTA Section */}
        <div className="mt-12 text-center">
          <button 
            onClick={() => onNavigate('diagnosis')}
            className="bg-white text-teal-700 font-poppins font-semibold px-10 py-4 rounded-full hover:bg-white/90 transition-all duration-300 shadow-xl hover:shadow-2xl hover:scale-105"
          >
            Start Your Analysis
          </button>
        </div>
      </div>
    </div>
  );
}

export default LearnMore;
