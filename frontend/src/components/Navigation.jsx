import React from 'react';

function Navigation({ onNavigate, currentView }) {
  return (
    <div className="flex items-center justify-center backdrop-blur-md bg-white/15 border border-white/30 rounded-full px-1 py-1 shadow-lg scale-[0.62] md:scale-90 lg:scale-100">
      <button 
        onClick={() => onNavigate('diagnosis')}
        className={`px-2 md:px-4 lg:px-6 py-1 md:py-2 lg:py-2.5 rounded-full flex items-center justify-center transition-all ${
          currentView === 'diagnosis' 
            ? 'bg-white shadow-sm' 
            : 'hover:bg-white/10'
        }`}
      >
        <p className={`font-inter font-medium text-[10px] md:text-xs leading-none ${
          currentView === 'diagnosis' ? 'text-gray-800' : 'text-white'
        }`}>
          Diagnosis
        </p>
      </button>
      <button 
        onClick={() => onNavigate('history')}
        className={`px-2 md:px-4 lg:px-6 py-1 md:py-2 lg:py-2.5 rounded-full flex items-center justify-center transition-all ${
          currentView === 'history' 
            ? 'bg-white shadow-sm' 
            : 'hover:bg-white/10'
        }`}
      >
        <p className={`font-inter font-medium text-[10px] md:text-xs leading-none ${
          currentView === 'history' ? 'text-gray-800' : 'text-white'
        }`}>
          History
        </p>
      </button>
      <button 
        onClick={() => onNavigate('about')}
        className={`px-2 md:px-4 lg:px-6 py-1 md:py-2 lg:py-2.5 rounded-full flex items-center justify-center transition-all ${
          currentView === 'about' 
            ? 'bg-white shadow-sm' 
            : 'hover:bg-white/10'
        }`}
      >
        <p className={`font-inter font-medium text-[10px] md:text-xs leading-none ${
          currentView === 'about' ? 'text-gray-800' : 'text-white'
        }`}>
          About Us
        </p>
      </button>
      <button 
        onClick={() => onNavigate('contact')}
        className={`px-2 md:px-4 lg:px-6 py-1 md:py-2 lg:py-2.5 rounded-full flex items-center justify-center transition-all ${
          currentView === 'contact' 
            ? 'bg-white shadow-sm' 
            : 'hover:bg-white/10'
        }`}
      >
        <p className={`font-inter font-medium text-[10px] md:text-xs leading-none ${
          currentView === 'contact' ? 'text-gray-800' : 'text-white'
        }`}>
          Contact
        </p>
      </button>
    </div>
  );
}

export default Navigation;
