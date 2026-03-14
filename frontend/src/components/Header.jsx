import React from 'react';
import Logo from './Logo';
import Navigation from './Navigation';
import { images } from '../assets/images';

function Header({ activePage, setActivePage, onNavigate, currentView, onProfileClick, onPatientManagementClick, onClinicFinderClick, selectedPatient }) {
  const handleNavigation = (page) => {
    if (onNavigate) {
      onNavigate(page);
    }
  };

  const getNavbarColor = () => {
    // Always show diagnosis page color when on diagnosis view
    if (currentView === 'diagnosis') {
      if (activePage === 'teeth') {
        return 'bg-gradient-to-r from-[#2E89B1] via-[#2E89B1] to-[#2E89B1] animate-gradient';
      } else if (activePage === 'hair') {
        return 'bg-gradient-to-r from-[#0d5f61] via-[#137c7e] to-[#0d5f61] animate-gradient';
      }
      return 'bg-gradient-to-r from-[#234e52] via-[#2c7a7b] to-[#234e52] animate-gradient';
    }
    // Default skin/derma color for other pages
    return 'bg-gradient-to-r from-[#234e52] via-[#2c7a7b] to-[#234e52] animate-gradient';
  };

  return (
    <div className={`fixed top-0 left-0 right-0 z-[100] h-[120px] md:h-[80px] lg:h-[15.6vh] shadow-lg transition-colors duration-700 backdrop-blur-md bg-opacity-90 bg-[length:200%_200%] ${getNavbarColor()}`}>
      <div className="relative w-full h-full">
        {/* Top Row: Logo and Action Buttons */}
        <div className="absolute top-0 left-0 right-0 flex items-center justify-between px-2 md:px-8 lg:px-[6.9vw] h-[60px] md:h-[40px] lg:h-[7.8vh] pt-5 md:pt-3 lg:pt-[2vh]">
          {/* Logo */}
          <div className="flex-shrink-0">
            <Logo onNavigate={handleNavigation} />
          </div>

          {/* Action Buttons */}
          <div className="flex items-center gap-1.5 md:gap-2 lg:gap-3">
          {/* Patient Management Button */}
          <button 
            onClick={onPatientManagementClick}
            className="bg-white/90 backdrop-blur-sm rounded-full w-9 h-9 md:w-11 md:h-11 lg:w-12 lg:h-12 flex items-center justify-center hover:bg-white transition-all shadow-lg hover:shadow-xl active:scale-95 relative"
            title="Patient Management"
          >
            <svg className="w-4 h-4 md:w-5 md:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
            {selectedPatient && (
              <div className="absolute -top-1 -right-1 w-4 h-4 bg-green-500 rounded-full border-2 border-white"></div>
            )}
          </button>

          {/* Stethoscope Button - Find Nearest Clinic */}
          <button 
            onClick={onClinicFinderClick}
            className="bg-white/90 backdrop-blur-sm rounded-full w-9 h-9 md:w-11 md:h-11 lg:w-12 lg:h-12 flex items-center justify-center hover:bg-white transition-all shadow-lg hover:shadow-xl active:scale-95"
            title="Find Nearest Clinic"
          >
            <svg className="w-4 h-4 md:w-5 md:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
            </svg>
          </button>

          {/* User Button */}
          <button 
            onClick={onProfileClick}
            className="bg-white/90 backdrop-blur-sm rounded-full w-9 h-9 md:w-11 md:h-11 lg:w-12 lg:h-12 flex items-center justify-center hover:bg-white transition-all shadow-lg hover:shadow-xl active:scale-95"
          >
            <svg className="w-4 h-4 md:w-5 md:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
            </svg>
          </button>
        </div>
        </div>

        {/* Bottom Row: Navigation Menu */}
        <div className="absolute left-[50%] -translate-x-1/2 top-[70px] md:top-[50px] lg:top-[7.8vh]">
          <Navigation onNavigate={handleNavigation} currentView={currentView} />
        </div>
      </div>
    </div>
  );
}

export default Header;
