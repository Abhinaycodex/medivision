import React, { useState, useRef, useEffect } from 'react';
import Header from './components/Header';
import Hero from './components/Hero';
import DiagnosisCards from './components/DiagnosisCards';
import Footer from './components/Footer';
import AboutUs from './components/AboutUs';
import LearnMore from './components/LearnMore';
import Contact from './components/Contact';
import History from './components/History';
import Auth from './components/Auth';
import Profile from './components/Profile';
import PatientManagement from './components/PatientManagement';

function App() {
  const [activePage, setActivePage] = useState('skin'); // 'skin', 'teeth', 'hair'
  const [uploadedImage, setUploadedImage] = useState(null);
  const [diagnosisResult, setDiagnosisResult] = useState(null);
  const [isTransitioning, setIsTransitioning] = useState(false);
  const [currentView, setCurrentView] = useState('diagnosis'); // 'diagnosis', 'about', 'history', 'contact', 'learnmore'
  const [user, setUser] = useState(null);
  const [showAuth, setShowAuth] = useState(false);
  const [showProfile, setShowProfile] = useState(false);
  const [showPatientManagement, setShowPatientManagement] = useState(false);
  const [showClinicSelector, setShowClinicSelector] = useState(false);
  const [selectedPatient, setSelectedPatient] = useState(null);
  const aboutRef = useRef(null);

  // Check for existing user session on mount
  useEffect(() => {
    const storedUser = localStorage.getItem('MediVisionUser');
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    }
  }, []);

  // Auto-select first patient on mount (only if user is logged in)
  useEffect(() => {
    if (!user) {
      setSelectedPatient(null);
      return;
    }
    const patientsKey = `MediVisionPatients_${user.email}`;
    const storedPatients = localStorage.getItem(patientsKey);
    if (storedPatients) {
      const patients = JSON.parse(storedPatients);
      if (patients.length > 0 && !selectedPatient) {
        setSelectedPatient(patients[0]);
      }
    }
  }, [selectedPatient, user]);

  const handleLogin = (userData) => {
    setUser(userData);
  };

  const handleLogout = () => {
    localStorage.removeItem('MediVisionUser');
    setUser(null);
    setShowProfile(false);
  };

  const handleUpdateProfile = (updatedUser) => {
    setUser(updatedUser);
  };

  const handleProfileClick = () => {
    if (user) {
      setShowProfile(true);
    } else {
      setShowAuth(true);
    }
  };

  const handlePatientManagementClick = () => {
    if (!user) {
      setShowAuth(true);
      return;
    }
    setShowPatientManagement(true);
  };

  const handleClinicFinderClick = () => {
    setShowClinicSelector(true);
  };

  const handleSelectClinicType = (clinicType) => {
    let searchQuery = '';
    switch(clinicType) {
      case 'derma':
        searchQuery = 'dermatology clinic near me';
        break;
      case 'dental':
        searchQuery = 'dental clinic near me';
        break;
      case 'hair':
        searchQuery = 'hair clinic near me';
        break;
      default:
        searchQuery = 'medical clinic near me';
    }
    window.open(`https://www.google.com/maps/search/${encodeURIComponent(searchQuery)}`, '_blank');
    setShowClinicSelector(false);
  };

  const handleImageUpload = async (file) => {
    // Convert file to data URL for storage
    const reader = new FileReader();
    reader.onloadend = async () => {
      const imageDataUrl = reader.result;
      setUploadedImage(imageDataUrl);
      
      // Call AI API for skin, teeth, and hair diagnosis
      if (activePage === 'skin' || activePage === 'teeth' || activePage === 'hair') {
        try {
          // Determine the correct API endpoint
          let endpoint;
          if (activePage === 'skin') {
            endpoint = 'http://localhost:5000/api/predict/skin';
          } else if (activePage === 'teeth') {
            endpoint = 'http://localhost:5000/api/predict/dental';
          } else if (activePage === 'hair') {
            endpoint = 'http://localhost:5000/api/predict/hairloss';
          }
          
          // Call Flask API
          const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({
              image: imageDataUrl
            })
          });

          if (!response.ok) {
            throw new Error('API request failed');
          }

          const data = await response.json();
          
          if (data.success) {
            const result = {
              type: activePage,
              confidence: Math.round(data.primary_prediction.confidence * 100),
              message: data.message,
              condition: data.primary_prediction.condition,
              is_high_risk: data.primary_prediction.is_high_risk,
              all_predictions: data.all_predictions
            };
            setDiagnosisResult(result);
          } else {
            throw new Error(data.error || 'Prediction failed');
          }
        } catch (error) {
          console.error('Error calling AI API:', error);
          // Fallback to mock result if API fails
          const result = {
            type: activePage,
            confidence: 0,
            message: `⚠️ Unable to connect to AI service. Please ensure the Flask API is running on port 5000. Error: ${error.message}`,
            error: true
          };
          setDiagnosisResult(result);
        }
      } else {
        // Mock diagnosis for hair (not yet implemented)
        setTimeout(() => {
          const result = {
            type: activePage,
            confidence: Math.floor(Math.random() * 20 + 80),
            message: `Analysis complete for ${activePage} diagnosis. Please consult a healthcare professional for confirmation.`,
          };
          setDiagnosisResult(result);
        }, 2000);
      }
    };
    reader.readAsDataURL(file);
  };

  const handleDiagnosisDone = () => {
    if (!uploadedImage || !diagnosisResult) {
      alert('No diagnosis to save.');
      return;
    }

    // Prompt for patient name (optional)
    const patientName = prompt('Enter patient name (optional, press OK to skip):') || 'Anonymous';

    // Create new diagnosis record
    const newDiagnosis = {
      id: Date.now(), // Unique ID based on timestamp
      patientName: patientName,
      type: activePage,
      date: new Date().toISOString(),
      image: uploadedImage,
      result: diagnosisResult.message,
      confidence: diagnosisResult.confidence,
      condition: diagnosisResult.condition || 'Unknown',
      is_high_risk: diagnosisResult.is_high_risk || false,
      all_predictions: diagnosisResult.all_predictions || []
    };

    // Save to localStorage (no login required)
    const historyKey = 'MediVisionDiagnosisHistory';
    const storedHistory = localStorage.getItem(historyKey);
    const history = storedHistory ? JSON.parse(storedHistory) : [];
    history.unshift(newDiagnosis); // Add to beginning of array
    
    // Keep only last 100 records to avoid storage issues
    if (history.length > 100) {
      history.pop();
    }
    
    localStorage.setItem(historyKey, JSON.stringify(history));
    
    alert('Diagnosis saved successfully! View it in the History section.');
    
    // Reset for next diagnosis
    setUploadedImage(null);
    setDiagnosisResult(null);
  };

  const handlePageChange = (page) => {
    if (page === activePage || isTransitioning) return;
    
    setIsTransitioning(true);
    setActivePage(page);
    setUploadedImage(null);
    setDiagnosisResult(null);
    
    // Reset transition state after animation completes
    setTimeout(() => {
      setIsTransitioning(false);
    }, 500);
  };

  const handleNavigation = (section) => {
    if (section === 'about') {
      setCurrentView('about');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } else if (section === 'diagnosis') {
      setCurrentView('diagnosis');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } else if (section === 'history') {
      setCurrentView('history');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } else if (section === 'contact') {
      setCurrentView('contact');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } else if (section === 'learnmore') {
      setCurrentView('learnmore');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  };

  return (
    <div className="w-full min-h-screen overflow-y-auto overflow-x-hidden bg-white">
      {currentView === 'diagnosis' && (
        <>
          <Header activePage={activePage} setActivePage={handlePageChange} onNavigate={handleNavigation} currentView={currentView} onProfileClick={handleProfileClick} onPatientManagementClick={handlePatientManagementClick} onClinicFinderClick={handleClinicFinderClick} selectedPatient={selectedPatient} />
          {/* Main Diagnosis Section */}
          <div className="relative w-full min-h-screen bg-white pt-[120px] md:pt-[80px] lg:pt-[15.6vh] transition-all duration-1000 ease-in-out">
            <Hero
              activePage={activePage} 
              onImageUpload={handleImageUpload}
              uploadedImage={uploadedImage}
              diagnosisResult={diagnosisResult}
              onPageChange={handlePageChange}
              onNavigate={handleNavigation}
              onDiagnosisDone={handleDiagnosisDone}
            />
            <DiagnosisCards activePage={activePage} setActivePage={handlePageChange} />
          </div>

          {/* Footer Section */}
          <div className={`relative w-full py-8 md:py-12 lg:py-16 px-4 md:px-8 lg:px-20 transition-colors duration-700 ${
            activePage === 'teeth' 
              ? 'bg-gradient-to-br from-[#2E89B1] to-[#2E89B1]' 
              : activePage === 'hair'
              ? 'bg-gradient-to-br from-[#0d5f61] to-[#137c7e]'
              : 'bg-gradient-to-br from-[#234e52] to-[#2c7a7b]'
          }`}>
            <div className="max-w-7xl mx-auto">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 md:gap-12">
                {/* MediVision Branding */}
                <div>
                  <h3 className="font-poppins text-xl font-bold text-white mb-4 tracking-wider">MediVision</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-6">
                    AI-powered health diagnosis platform providing intelligent insights into your health.
                  </p>
                  <div className="flex gap-4">
                    <a href="https://www.facebook.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Facebook">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                      </svg>
                    </a>
                    <a href="https://twitter.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Twitter">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
                      </svg>
                    </a>
                    <a href="mailto:support@MediVision.com" className="text-white/80 hover:text-white transition-colors" aria-label="Email">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M1.5 8.67v8.58a3 3 0 003 3h15a3 3 0 003-3V8.67l-8.928 5.493a3 3 0 01-3.144 0L1.5 8.67z"/>
                        <path d="M22.5 6.908V6.75a3 3 0 00-3-3h-15a3 3 0 00-3 3v.158l9.714 5.978a1.5 1.5 0 001.572 0L22.5 6.908z"/>
                      </svg>
                    </a>
                  </div>
                </div>

                {/* Services */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Quick Links</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => handleNavigation('diagnosis')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> History
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('about')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> About Us
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('contact')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Contact
                      </button>
                    </li>
                  </ul>
                </div>

                {/* Services */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Services</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => handlePageChange('skin')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Skin Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handlePageChange('teeth')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Teeth Analysis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handlePageChange('hair')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Hair Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> View History
                      </button>
                    </li>
                  </ul>
                </div>

                {/* About Us */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">About Us</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-4">
                    MediVision is dedicated to making healthcare accessible through artificial intelligence. Our mission is to empower individuals with intelligent health insights.
                  </p>
                  <div className="space-y-2">
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>✉</span>
                      <span className="font-inter">Email: support@MediVision.com</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📞</span>
                      <span className="font-inter">Phone: +91 98765 43210</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📍</span>
                      <span className="font-inter">Block A-42, Connaught Place, New Delhi, Delhi 110001</span>
                    </div>
                  </div>
                </div>
              </div>

              <div className="border-t border-white/20 mt-12 pt-8 flex justify-end items-center">
                <div className="flex gap-6">
                  <a href="#" className="font-inter text-sm text-white/60 hover:text-white transition-colors">Privacy Policy</a>
                  <span className="text-white/40">|</span>
                  <a href="#" className="font-inter text-sm text-white/60 hover:text-white transition-colors">Terms of Service</a>
                  <span className="text-white/40">|</span>
                  <a href="#" className="font-inter text-sm text-white/60 hover:text-white transition-colors">Cookie Policy</a>
                </div>
              </div>
            </div>
          </div>
        </>
      )}

      {currentView === 'learnmore' && <LearnMore onNavigate={handleNavigation} />}

      {currentView === 'about' && (
        <>
          <Header activePage={activePage} setActivePage={handlePageChange} onNavigate={handleNavigation} currentView={currentView} onProfileClick={handleProfileClick} onPatientManagementClick={handlePatientManagementClick} onClinicFinderClick={handleClinicFinderClick} selectedPatient={selectedPatient} />
          <div className="pt-[120px] md:pt-[80px] lg:pt-[15.6vh] transition-all duration-1000 ease-in-out">
            <AboutUs />
          </div>
          
          {/* Footer Section */}
          <div className="relative w-full bg-gradient-to-br from-[#234e52] to-[#2c7a7b] py-8 md:py-12 lg:py-16 px-4 md:px-8 lg:px-20 transition-colors duration-700">
            <div className="max-w-7xl mx-auto">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 md:gap-12">
                {/* MediVision Branding */}
                <div>
                  <h3 className="font-poppins text-xl font-bold text-white mb-4 tracking-wider">MediVision</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-6">
                    AI-powered health diagnosis platform providing intelligent insights into your health.
                  </p>
                  <div className="flex gap-4">
                    <a href="https://www.facebook.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Facebook">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                      </svg>
                    </a>
                    <a href="https://twitter.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Twitter">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
                      </svg>
                    </a>
                    <a href="mailto:support@MediVision.com" className="text-white/80 hover:text-white transition-colors" aria-label="Email">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M1.5 8.67v8.58a3 3 0 003 3h15a3 3 0 003-3V8.67l-8.928 5.493a3 3 0 01-3.144 0L1.5 8.67z"/>
                        <path d="M22.5 6.908V6.75a3 3 0 00-3-3h-15a3 3 0 00-3 3v.158l9.714 5.978a1.5 1.5 0 001.572 0L22.5 6.908z"/>
                      </svg>
                    </a>
                  </div>
                </div>

                {/* Quick Links */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Quick Links</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => handleNavigation('diagnosis')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> History
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('about')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> About Us
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('contact')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Contact
                      </button>
                    </li>
                  </ul>
                </div>

                {/* Services */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Services</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('skin'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Skin Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('teeth'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Teeth Analysis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('hair'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Hair Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> View History
                      </button>
                    </li>
                  </ul>
                </div>

                {/* About Us */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">About Us</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-4">
                    MediVision is dedicated to making healthcare accessible through artificial intelligence. Our mission is to empower individuals with intelligent health insights.
                  </p>
                  <div className="space-y-2">
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>✉</span>
                      <span className="font-inter">Email: support@MediVision.com</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📞</span>
                      <span className="font-inter">Phone: +91 98765 43210</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📍</span>
                      <span className="font-inter">Block A-42, Connaught Place, New Delhi, Delhi 110001</span>
                    </div>
                  </div>
                </div>
              </div>

              <div className="border-t border-white/20 mt-8 md:mt-12 pt-6 md:pt-8 flex flex-col md:flex-row justify-center md:justify-end items-center gap-4 md:gap-0">
                <div className="flex flex-wrap justify-center gap-4 md:gap-6">
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Privacy Policy</a>
                  <span className="text-white/40 hidden md:inline">|</span>
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Terms of Service</a>
                  <span className="text-white/40 hidden md:inline">|</span>
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Cookie Policy</a>
                </div>
              </div>
            </div>
          </div>
        </>
      )}

      {currentView === 'history' && (
        <>
          <Header activePage={activePage} setActivePage={handlePageChange} onNavigate={handleNavigation} currentView={currentView} onProfileClick={handleProfileClick} onPatientManagementClick={handlePatientManagementClick} onClinicFinderClick={handleClinicFinderClick} selectedPatient={selectedPatient} />
          <div className="pt-[120px] md:pt-[80px] lg:pt-[15.6vh] transition-all duration-1000 ease-in-out">
            <History onNavigate={handleNavigation} user={user} />
          </div>
          
          {/* Footer Section */}
          <div className="relative w-full bg-gradient-to-br from-[#234e52] to-[#2c7a7b] py-8 md:py-12 lg:py-16 px-4 md:px-8 lg:px-20 transition-colors duration-700">
            <div className="max-w-7xl mx-auto">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 md:gap-12">
                {/* MediVision Branding */}
                <div>
                  <h3 className="font-poppins text-xl font-bold text-white mb-4 tracking-wider">MediVision</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-6">
                    AI-powered health diagnosis platform providing intelligent insights into your health.
                  </p>
                  <div className="flex gap-4">
                    <a href="https://www.facebook.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Facebook">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                      </svg>
                    </a>
                    <a href="https://twitter.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Twitter">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
                      </svg>
                    </a>
                    <a href="mailto:support@MediVision.com" className="text-white/80 hover:text-white transition-colors" aria-label="Email">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M1.5 8.67v8.58a3 3 0 003 3h15a3 3 0 003-3V8.67l-8.928 5.493a3 3 0 01-3.144 0L1.5 8.67z"/>
                        <path d="M22.5 6.908V6.75a3 3 0 00-3-3h-15a3 3 0 00-3 3v.158l9.714 5.978a1.5 1.5 0 001.572 0L22.5 6.908z"/>
                      </svg>
                    </a>
                  </div>
                </div>

                {/* Quick Links */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Quick Links</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => handleNavigation('diagnosis')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> History
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('about')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> About Us
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('contact')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Contact
                      </button>
                    </li>
                  </ul>
                </div>

                {/* Services */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Services</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('skin'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Skin Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('teeth'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Teeth Analysis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('hair'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Hair Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> View History
                      </button>
                    </li>
                  </ul>
                </div>

                {/* About Us */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">About Us</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-4">
                    MediVision is dedicated to making healthcare accessible through artificial intelligence. Our mission is to empower individuals with intelligent health insights.
                  </p>
                  <div className="space-y-2">
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>✉</span>
                      <span className="font-inter">Email: support@MediVision.com</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📞</span>
                      <span className="font-inter">Phone: +91 98765 43210</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📍</span>
                      <span className="font-inter">Block A-42, Connaught Place, New Delhi, Delhi 110001</span>
                    </div>
                  </div>
                </div>
              </div>

              <div className="border-t border-white/20 mt-8 md:mt-12 pt-6 md:pt-8 flex flex-col md:flex-row justify-center md:justify-end items-center gap-4 md:gap-0">
                <div className="flex flex-wrap justify-center gap-4 md:gap-6">
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Privacy Policy</a>
                  <span className="text-white/40 hidden md:inline">|</span>
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Terms of Service</a>
                  <span className="text-white/40 hidden md:inline">|</span>
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Cookie Policy</a>
                </div>
              </div>
            </div>
          </div>
        </>
      )}

      {currentView === 'contact' && (
        <>
          <Header activePage={activePage} setActivePage={handlePageChange} onNavigate={handleNavigation} currentView={currentView} onProfileClick={handleProfileClick} onPatientManagementClick={handlePatientManagementClick} onClinicFinderClick={handleClinicFinderClick} selectedPatient={selectedPatient} />
          <div className="pt-[120px] md:pt-[80px] lg:pt-[15.6vh] transition-all duration-1000 ease-in-out">
            <Contact />
          </div>
          
          {/* Footer Section */}
          <div className="relative w-full bg-gradient-to-br from-[#234e52] to-[#2c7a7b] py-8 md:py-12 lg:py-16 px-4 md:px-8 lg:px-20 transition-colors duration-700">
            <div className="max-w-7xl mx-auto">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 md:gap-12">
                {/* MediVision Branding */}
                <div>
                  <h3 className="font-poppins text-xl font-bold text-white mb-4 tracking-wider">MediVision</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-6">
                    AI-powered health diagnosis platform providing intelligent insights into your health.
                  </p>
                  <div className="flex gap-4">
                    <a href="https://www.facebook.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Facebook">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                      </svg>
                    </a>
                    <a href="https://twitter.com" target="_blank" rel="noopener noreferrer" className="text-white/80 hover:text-white transition-colors" aria-label="Twitter">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
                      </svg>
                    </a>
                    <a href="mailto:support@MediVision.com" className="text-white/80 hover:text-white transition-colors" aria-label="Email">
                      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M1.5 8.67v8.58a3 3 0 003 3h15a3 3 0 003-3V8.67l-8.928 5.493a3 3 0 01-3.144 0L1.5 8.67z"/>
                        <path d="M22.5 6.908V6.75a3 3 0 00-3-3h-15a3 3 0 00-3 3v.158l9.714 5.978a1.5 1.5 0 001.572 0L22.5 6.908z"/>
                      </svg>
                    </a>
                  </div>
                </div>

                {/* Quick Links */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Quick Links</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => handleNavigation('diagnosis')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> History
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('about')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> About Us
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('contact')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Contact
                      </button>
                    </li>
                  </ul>
                </div>

                {/* Services */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">Services</h3>
                  <ul className="space-y-2">
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('skin'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Skin Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('teeth'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Teeth Analysis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => { handleNavigation('diagnosis'); handlePageChange('hair'); }} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> Hair Diagnosis
                      </button>
                    </li>
                    <li>
                      <button onClick={() => handleNavigation('history')} className="font-inter text-sm text-white/80 hover:text-white transition-colors flex items-center gap-2">
                        <span>•</span> View History
                      </button>
                    </li>
                  </ul>
                </div>

                {/* About Us */}
                <div>
                  <h3 className="font-poppins text-lg font-semibold text-white mb-4">About Us</h3>
                  <p className="font-inter text-sm text-white/80 leading-relaxed mb-4">
                    MediVision is dedicated to making healthcare accessible through artificial intelligence. Our mission is to empower individuals with intelligent health insights.
                  </p>
                  <div className="space-y-2">
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>✉</span>
                      <span className="font-inter">Email: support@MediVision.com</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📞</span>
                      <span className="font-inter">Phone: +91 98765 43210</span>
                    </div>
                    <div className="flex items-center gap-2 text-sm text-white/80">
                      <span>📍</span>
                      <span className="font-inter">Block A-42, Connaught Place, New Delhi, Delhi 110001</span>
                    </div>
                  </div>
                </div>
              </div>

              <div className="border-t border-white/20 mt-8 md:mt-12 pt-6 md:pt-8 flex flex-col md:flex-row justify-center md:justify-end items-center gap-4 md:gap-0">
                <div className="flex flex-wrap justify-center gap-4 md:gap-6">
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Privacy Policy</a>
                  <span className="text-white/40 hidden md:inline">|</span>
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Terms of Service</a>
                  <span className="text-white/40 hidden md:inline">|</span>
                  <a href="#" className="font-inter text-xs md:text-sm text-white/60 hover:text-white transition-colors">Cookie Policy</a>
                </div>
              </div>
            </div>
          </div>
        </>
      )}

      {/* Auth Modal */}
      {showAuth && <Auth onClose={() => setShowAuth(false)} onLogin={handleLogin} />}

      {/* Profile Modal */}
      {showProfile && user && (
        <Profile 
          user={user} 
          onClose={() => setShowProfile(false)} 
          onUpdateProfile={handleUpdateProfile}
          onLogout={handleLogout}
        />
      )}

      {/* Patient Management Modal */}
      {showPatientManagement && user && (
        <PatientManagement 
          onClose={() => setShowPatientManagement(false)}
          selectedPatient={selectedPatient}
          onSelectPatient={setSelectedPatient}
          user={user}
        />
      )}

      {/* Clinic Selector Modal */}
      {showClinicSelector && (
        <div 
          className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[150] flex items-center justify-center p-4"
          onClick={() => setShowClinicSelector(false)}
        >
          <div 
            className="bg-white rounded-3xl shadow-2xl max-w-md w-full p-8 relative"
            onClick={(e) => e.stopPropagation()}
          >
            <button
              onClick={() => setShowClinicSelector(false)}
              className="absolute top-6 right-6 text-gray-400 hover:text-gray-600 transition-colors"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>

            <div className="text-center mb-6">
              <div className="w-16 h-16 bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac] rounded-full mx-auto mb-4 flex items-center justify-center">
                <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
              </div>
              <h2 className="font-poppins text-2xl font-bold text-gray-800 mb-2">Find Nearest Clinic</h2>
              <p className="font-inter text-gray-600 text-sm">Select the type of clinic you want to find</p>
            </div>

            <div className="space-y-3">
              <button
                onClick={() => handleSelectClinicType('derma')}
                className="w-full bg-gradient-to-r from-[#234e52] to-[#2c7a7b] text-white font-poppins font-semibold py-4 px-6 rounded-xl hover:shadow-lg transition-all duration-300 transform hover:scale-105 active:scale-95 flex items-center justify-between"
              >
                <span>Dermatology Clinic</span>
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </button>

              <button
                onClick={() => handleSelectClinicType('dental')}
                className="w-full bg-gradient-to-r from-[#1f6a7f] to-[#2888A0] text-white font-poppins font-semibold py-4 px-6 rounded-xl hover:shadow-lg transition-all duration-300 transform hover:scale-105 active:scale-95 flex items-center justify-between"
              >
                <span>Dental Clinic</span>
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </button>

              <button
                onClick={() => handleSelectClinicType('hair')}
                className="w-full bg-gradient-to-r from-[#0d5f61] to-[#137c7e] text-white font-poppins font-semibold py-4 px-6 rounded-xl hover:shadow-lg transition-all duration-300 transform hover:scale-105 active:scale-95 flex items-center justify-between"
              >
                <span>Hair/Trichology Clinic</span>
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
