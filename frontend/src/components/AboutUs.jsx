import React from 'react';
import { images } from '../assets/images';

function AboutUs() {
  return (
    <div className="relative w-full min-h-screen bg-gradient-to-br from-[#2c7a7b] via-[#319795] to-[#38b2ac] py-12 md:py-16 lg:py-20 px-4 md:px-8 lg:px-20">
      <div className="max-w-5xl mx-auto">
        <h2 className="font-poppins text-3xl md:text-4xl lg:text-5xl font-bold text-white mb-6 md:mb-8">About MediVision</h2>
        <div className="space-y-4 md:space-y-6 text-white/90">
          <p className="font-inter text-base md:text-lg leading-relaxed">
            Welcome to MediVision, your AI-powered medical diagnosis platform. We leverage cutting-edge artificial intelligence 
            to provide preliminary health assessments for skin, dental, and hair conditions.
          </p>
          <p className="font-inter text-base md:text-lg leading-relaxed">
            Our platform combines advanced machine learning algorithms with medical expertise to help you 
            understand potential health concerns. Simply upload an image, and our AI will analyze it to 
            provide insights and recommendations.
          </p>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 md:gap-8 mt-8 md:mt-12">
            <div className="bg-white/10 backdrop-blur-sm rounded-2xl p-6 hover:bg-white/20 transition-all">
              <div className="mb-4 w-24 h-24 md:w-32 md:h-32 mx-auto">
                <img 
                  src={images["derma.png"]} 
                  alt="Dermatology" 
                  className="w-full h-full object-contain"
                />
              </div>
              <h3 className="font-poppins text-lg md:text-xl font-semibold mb-2">Dermatology</h3>
              <p className="font-inter text-sm text-white/80">
                Advanced skin condition analysis using deep learning models trained on thousands of cases.
              </p>
            </div>
            <div className="bg-white/10 backdrop-blur-sm rounded-2xl p-6 hover:bg-white/20 transition-all">
              <div className="mb-4 w-24 h-24 md:w-32 md:h-32 mx-auto">
                <img 
                  src={images["dental.png"]} 
                  alt="Dental Care" 
                  className="w-full h-full object-contain"
                />
              </div>
              <h3 className="font-poppins text-lg md:text-xl font-semibold mb-2">Dental Care</h3>
              <p className="font-inter text-sm text-white/80">
                Comprehensive dental health assessment to identify potential issues early.
              </p>
            </div>
            <div className="bg-white/10 backdrop-blur-sm rounded-2xl p-6 hover:bg-white/20 transition-all">
              <div className="mb-4 w-24 h-24 md:w-32 md:h-32 mx-auto">
                <img 
                  src={images["tricho.png"]} 
                  alt="Trichology" 
                  className="w-full h-full object-contain"
                />
              </div>
              <h3 className="font-poppins text-lg md:text-xl font-semibold mb-2">Trichology</h3>
              <p className="font-inter text-sm text-white/80">
                Detailed hair and scalp analysis for personalized care recommendations.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default AboutUs;
