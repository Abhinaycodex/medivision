import React, { useState } from 'react';

// Loading Animation Component
const GeminiLoadingAnimation = ({ message = "AI is thinking..." }) => (
  <div className="flex flex-col items-center justify-center py-12 animate-in fade-in duration-500">
    <div className="relative w-24 h-24 mb-6">
      {/* Outer rotating ring */}
      <div className="absolute inset-0 border-4 border-transparent border-t-purple-500 border-r-blue-500 rounded-full animate-spin"></div>
      {/* Middle rotating ring */}
      <div className="absolute inset-2 border-4 border-transparent border-t-blue-500 border-r-cyan-500 rounded-full animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }}></div>
      {/* Inner pulsing circle */}
      <div className="absolute inset-4 bg-gradient-to-br from-purple-400 to-blue-500 rounded-full animate-pulse"></div>
      {/* Sparkle effect */}
      <div className="absolute inset-0 flex items-center justify-center">
        <span className="text-3xl animate-bounce">✨</span>
      </div>
    </div>
    
    <div className="text-center space-y-2">
      <p className="text-lg font-semibold text-slate-700 animate-pulse">{message}</p>
      <p className="text-sm text-slate-500">This may take a few moments...</p>
      
      {/* Animated dots */}
      <div className="flex justify-center gap-2 mt-4">
        <div className="w-2 h-2 bg-purple-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
        <div className="w-2 h-2 bg-blue-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
        <div className="w-2 h-2 bg-cyan-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
      </div>
    </div>
  </div>
);

function AdvancedFeaturesDashboard({ onClose, diagnosisResult, activeType }) {
  const [activeFeature, setActiveFeature] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  
  // Feature 1: Symptom Checker State
  const [symptoms, setSymptoms] = useState('');
  
  // Feature 2: Provider Finder State
  const [urgency, setUrgency] = useState('routine');
  
  // Feature 3: Medication Checker State
  const [currentMeds, setCurrentMeds] = useState('');
  const [proposedMed, setProposedMed] = useState('');
  
  // Feature 4: Risk Calculator State
  const [riskAge, setRiskAge] = useState('');
  const [riskGender, setRiskGender] = useState('male');
  const [riskBMI, setRiskBMI] = useState('');
  const [riskSmoking, setRiskSmoking] = useState(false);
  const [riskExercise, setRiskExercise] = useState('moderate');
  
  const handleSymptomCheck = async () => {
    if (!symptoms.trim()) {
      alert('Please enter your symptoms');
      return;
    }
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/api/analyze-symptoms', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          symptoms: symptoms,
          context: 'dental'
        })
      });
      
      const data = await response.json();
      setResult(data.analysis);
    } catch (error) {
      alert('Error: ' + error.message);
} finally {
      setLoading(false);
    }
  };
  
  const handleProviderSearch = async () => {
    if (!diagnosisResult || !diagnosisResult.condition) {
      alert('Please complete a diagnosis first');
      return;
    }
    
    setLoading(true);
    try {
      // Determine specialty type based on diagnosis type
      let specialtyType = null;
      // Use activeType prop if available, otherwise fallback to diagnosisResult.type
      const type = activeType || (diagnosisResult && diagnosisResult.type);
      
      if (type) {
        if (type === 'teeth' || type === 'dental') specialtyType = 'dental';
        else if (type === 'skin' || type === 'derma') specialtyType = 'dermatology';
        else if (type === 'hair') specialtyType = 'dermatology'; // Dermatologists treat hair conditions
      }

      // Don't hardcode specialty_type, let backend auto-detect based on condition unless we have explicit type
      const response = await fetch('http://localhost:5000/api/find-providers', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          condition: diagnosisResult.condition,
          urgency: urgency,
          specialty_type: specialtyType
        })
      });
      
      const data = await response.json();
      // data.providers contains the full result object, we need the list of providers array inside it
      if (data.providers && Array.isArray(data.providers.providers)) {
        setResult(data.providers.providers);
      } else if (Array.isArray(data.providers)) {
        setResult(data.providers);
      } else {
        setResult([]);
      }
    } catch (error) {
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };
  
  const handleMedicationCheck = async () => {
    if (!currentMeds.trim() || !proposedMed.trim()) {
      alert('Please enter both current and proposed medications');
      return;
    }
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/api/check-medications', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          current_medications: currentMeds.split(',').map(m => m.trim()),
          proposed_treatment: proposedMed
        })
      });
      
      const data = await response.json();
      setResult(data.interaction_check);
    } catch (error) {
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };
  
  const handleNutritionPlan = async () => {
    if (!diagnosisResult || !diagnosisResult.condition) {
      alert('Please complete a diagnosis first');
      return;
    }
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/api/nutrition-plan', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          condition: diagnosisResult.condition,
          condition_type: 'dental'
        })
      });
      
      const data = await response.json();
      setResult(data.nutrition_plan);
    } catch (error) {
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };
  
  const handleHomeRemedies = async () => {
    // Always use diagnosed condition
    const condition = diagnosisResult?.condition;
    
    if (!condition) {
      alert('Please complete a diagnosis first');
      return;
    }
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/api/home-remedies', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          condition: condition,
          severity: 'moderate'
        })
      });
      
      const data = await response.json();
      setResult(data);
    } catch (error) {
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };
  
  const handleRiskCalculation = async () => {
    if (!riskAge || !riskGender) {
      alert('Please enter age and gender');
      return;
    }
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/api/calculate-risk', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          age: parseInt(riskAge),
          gender: riskGender,
          bmi: riskBMI ? parseFloat(riskBMI) : null,
          smoking: riskSmoking,
          exercise: riskExercise,
          existing_conditions: diagnosisResult?.condition ? [diagnosisResult.condition] : [],
          sun_exposure: 'moderate'
        })
      });
      
      const data = await response.json();
      setResult(data.risk_assessment);
    } catch (error) {
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const features = [
    {
      id: 'symptoms',
      icon: '🩺',
      title: 'AI Symptom Checker',
      description: 'Analyze symptoms with medical-grade AI',
      color: 'from-blue-500 to-indigo-600',
      bgColor: 'bg-blue-50'
    },
    {
      id: 'providers',
      icon: '🏥',
      title: 'Find Providers',
      description: 'Find top-rated specialists near you',
      color: 'from-violet-500 to-purple-600',
      bgColor: 'bg-violet-50'
    },
    {
      id: 'medication',
      icon: '💊',
      title: 'Medication Safety',
      description: 'Check interactions & drug safety',
      color: 'from-rose-500 to-red-600',
      bgColor: 'bg-rose-50'
    },
    {
      id: 'nutrition',
      icon: '🥗',
      title: 'Nutrition Plan',
      description: 'Personalized diet for your condition',
      color: 'from-amber-400 to-orange-500',
      bgColor: 'bg-amber-50'
    },
    {
      id: 'remedies',
      icon: '🏠',
      title: 'Home Remedies',
      description: 'Evidence-based home care guide',
      color: 'from-cyan-500 to-blue-600',
      bgColor: 'bg-cyan-50'
    },
    {
      id: 'risk',
      icon: '📊',
      title: 'Risk Calculator',
      description: 'Long-term health risk assessment',
      color: 'from-slate-700 to-gray-800',
      bgColor: 'bg-gray-50'
    }
  ];

  return (
    <div className="fixed inset-0 bg-black/80 backdrop-blur-md z-[200] flex items-center justify-center p-4 animate-in fade-in duration-200">
      <div className="bg-white rounded-3xl shadow-2xl w-full max-w-6xl max-h-[90vh] overflow-hidden flex flex-col animate-in zoom-in-95 duration-300">
        {/* Header */}
        <div className="bg-gradient-to-r from-slate-900 via-slate-800 to-slate-900 p-8 text-white shrink-0 relative overflow-hidden">
          <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')] opacity-10"></div>
          <div className="relative z-10 flex items-center justify-between">
            <div>
              <h2 className="font-poppins text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-200 to-white mb-2 flex items-center gap-3">
                <span className="text-4xl">✨</span> 
                Advanced Medical Suite
              </h2>
              <p className="text-slate-300 text-lg font-light tracking-wide">
                {activeFeature ? features.find(f => f.id === activeFeature)?.title : 'Professional AI Healthcare Tools'}
              </p>
            </div>
            <button
              onClick={onClose}
              className="text-white/60 hover:text-white hover:bg-white/10 p-3 rounded-full transition-all duration-200 backdrop-blur-sm"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <div className="p-8 overflow-y-auto flex-1 bg-slate-50 custom-scrollbar">
          {!activeFeature ? (
            // Feature Selection Grid
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
              {features.map((feature) => (
                <button
                  key={feature.id}
                  onClick={() => {
                    setActiveFeature(feature.id);
                    setResult(null);
                  }}
                  className="group relative bg-white p-6 rounded-2xl shadow-sm hover:shadow-xl border border-slate-100 hover:border-blue-100 transition-all duration-300 text-left flex flex-col h-full overflow-hidden"
                >
                  <div className={`absolute inset-0 bg-gradient-to-br ${feature.color} opacity-0 group-hover:opacity-5 transition-opacity duration-500`}></div>
                  
                  <div className={`w-16 h-16 rounded-2xl bg-gradient-to-br ${feature.color} flex items-center justify-center text-3xl shadow-lg mb-6 group-hover:scale-110 transition-transform duration-300 text-white`}>
                    {feature.icon}
                  </div>
                  
                  <h3 className="font-bold text-xl text-slate-800 mb-2 group-hover:text-blue-700 transition-colors">
                    {feature.title}
                  </h3>
                  
                  <p className="text-slate-500 text-sm leading-relaxed">
                    {feature.description}
                  </p>
                  
                  <div className="mt-auto pt-4 flex items-center text-blue-600 text-sm font-semibold opacity-0 group-hover:opacity-100 transform translate-y-2 group-hover:translate-y-0 transition-all duration-300">
                    Open Tool <span className="ml-1">→</span>
                  </div>
                </button>
              ))}
            </div>
          ) : (
            // Active Feature View
            <div className="max-w-4xl mx-auto animate-in slide-in-from-bottom-4 duration-500">
              <button
                onClick={() => {
                  setActiveFeature(null);
                  setResult(null);
                }}
                className="mb-8 flex items-center text-slate-500 hover:text-blue-600 font-medium transition-colors group"
              >
                <div className="w-8 h-8 rounded-full bg-white shadow-sm flex items-center justify-center mr-3 group-hover:shadow-md transition-all border border-slate-100">
                  <svg className="w-4 h-4 transform group-hover:-translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
                  </svg>
                </div>
                Back to Dashboard
              </button>
              
              <div className="bg-white rounded-2xl shadow-xl border border-slate-100 overflow-hidden">
                <div className="p-8">
                  {/* Symptom Checker */}
                  {activeFeature === 'symptoms' && (
                    <div className="space-y-6">
                      <div className="bg-blue-50/50 p-6 rounded-2xl border border-blue-100">
                        <h3 className="font-bold text-2xl text-slate-800 mb-4 flex items-center">
                          <span className="text-4xl mr-4 bg-white p-2 rounded-xl shadow-sm">🩺</span>
                          AI Symptom Checker
                        </h3>
                        <p className="text-slate-600 mb-4 text-lg">
                          Describe your symptoms in plain English and get an intelligent analysis.
                        </p>
                        
                        <textarea
                          value={symptoms}
                          onChange={(e) => setSymptoms(e.target.value)}
                          placeholder="e.g., I have a sharp pain in my lower left tooth when drinking cold water..."
                          className="w-full px-6 py-4 border border-slate-200 rounded-xl focus:ring-4 focus:ring-blue-100 focus:border-blue-500 transition-all text-lg shadow-sm"
                          rows="4"
                        />
                        
                        <div className="mt-4 flex justify-end">
                          <button
                            onClick={handleSymptomCheck}
                            disabled={loading}
                            className="bg-blue-600 text-white px-8 py-3 rounded-xl font-semibold hover:bg-blue-700 hover:shadow-lg hover:-translate-y-0.5 transition-all disabled:opacity-50 disabled:hover:translate-y-0 flex items-center"
                          >
                            {loading ? (
                              <span className="flex items-center">
                                <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                </svg>
                                Analyzing...
                              </span>
                            ) : (
                              'Analyze Symptoms'
                            )}
                          </button>
                        </div>
                      </div>
                      
                      {loading && <GeminiLoadingAnimation message="Analyzing your symptoms..." />}
                      
                      {result && !loading && (
                        <div className="bg-white border border-slate-200 p-8 rounded-2xl shadow-sm animate-in fade-in slide-in-from-bottom-4 duration-500">
                          <div className="flex items-start mb-6">
                            <div className={`p-3 rounded-xl mr-4 shrink-0 ${
                              result.urgency.level === 'emergency' ? 'bg-red-100 text-red-600' :
                              result.urgency.level === 'urgent' ? 'bg-orange-100 text-orange-600' :
                              'bg-green-100 text-green-600'
                            }`}>
                              <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                              </svg>
                            </div>
                            <div>
                              <h4 className="font-bold text-xl text-slate-800 mb-1">Analysis Result</h4>
                              <div className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium ${
                                result.urgency.level === 'emergency' ? 'bg-red-100 text-red-700' :
                                result.urgency.level === 'urgent' ? 'bg-orange-100 text-orange-700' :
                                'bg-green-100 text-green-700'
                              }`}>
                                {result.urgency.level.toUpperCase()}
                              </div>
                            </div>
                          </div>
                          
                          <div className="grid gap-6">
                            {result.potential_conditions && result.potential_conditions.length > 0 && (
                              <div className="bg-slate-50 p-5 rounded-xl border border-slate-100">
                                <h5 className="font-semibold text-slate-700 mb-3 flex items-center">
                                  <span className="mr-2">🔍</span> Potential Conditions
                                </h5>
                                <div className="space-y-2">
                                  {result.potential_conditions.map((condition, i) => (
                                    <div key={i} className="flex items-center text-slate-600">
                                      <span className="w-2 h-2 bg-blue-400 rounded-full mr-3"></span>
                                      {condition}
                                    </div>
                                  ))}
                                </div>
                              </div>
                            )}
                            
                            {result.recommendation && result.recommendation.length > 0 && (
                              <div>
                                <h5 className="font-semibold text-slate-700 mb-3">Recommended Actions</h5>
                                <div className="space-y-3">
                                    {result.recommendation.map((rec, i) => (
                                    <div key={i} className="flex items-start bg-blue-50 p-4 rounded-xl text-blue-800 border border-blue-100">
                                      <span className="mr-3 mt-1">👉</span>
                                      {rec}
                                    </div>
                                  ))}
                                </div>
                              </div>
                            )}
                          </div>
                        </div>
                      )}
                    </div>
                  )}

                  {/* Provider Finder */}
                  {activeFeature === 'providers' && (
                    <div className="space-y-6">
                      <div className="bg-violet-50/50 p-6 rounded-2xl border border-violet-100">
                        <h3 className="font-bold text-2xl text-slate-800 mb-4 flex items-center">
                          <span className="text-4xl mr-4 bg-white p-2 rounded-xl shadow-sm">🏥</span>
                          Find Specialists
                        </h3>
                        
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                          <div>
                            <label className="block text-sm font-medium text-slate-600 mb-2">Urgency Level</label>
                            <select 
                              value={urgency}
                              onChange={(e) => setUrgency(e.target.value)}
                              className="w-full px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-violet-100 focus:border-violet-500"
                            >
                              <option value="routine">Routine Check-up</option>
                              <option value="urgent">Urgent (within 24h)</option>
                            </select>
                          </div>
                          
                          <div className="flex items-end">
                            <button
                              onClick={handleProviderSearch}
                              disabled={loading || !diagnosisResult?.condition}
                              className="w-full bg-violet-600 text-white py-3 rounded-xl font-semibold hover:bg-violet-700 hover:shadow-lg transition-all disabled:opacity-50 h-[50px]"
                            >
                              {loading ? 'Searching...' : 'Find Doctors'}
                            </button>
                          </div>
                        </div>
                        
                        {!diagnosisResult?.condition && (
                          <div className="flex items-center p-4 bg-amber-50 text-amber-800 rounded-xl border border-amber-100">
                            <span className="text-2xl mr-3">⚠️</span>
                            Please complete a diagnosis first to find the right specialists.
                          </div>
                        )}
                      </div>
                      
                      {result && (
                        <div className="grid gap-4 animate-in fade-in slide-in-from-bottom-4 duration-500">
                          {result.map((provider, i) => (
                            <div key={i} className="bg-white border border-slate-200 p-6 rounded-xl hover:shadow-md transition-shadow flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
                              <div>
                                <div className="flex items-center gap-3 mb-1">
                                  <h4 className="font-bold text-lg text-slate-800">{provider.name}</h4>
                                  <span className="bg-violet-100 text-violet-700 px-2 py-0.5 rounded-md text-xs font-bold uppercase">
                                    {provider.specialty}
                                  </span>
                                </div>
                                <div className="text-slate-600 text-sm mb-2">{provider.practice_name}</div>
                                <div className="flex items-center gap-4 text-sm text-slate-500">
                                  <span className="flex items-center">
                                    <span className="text-yellow-400 mr-1">★</span> {provider.rating} ({provider.reviews_count})
                                  </span>
                                  <span>•</span>
                                  <span>{provider.distance} km away</span>
                                  <span>•</span>
                                  <span className="text-emerald-600 font-medium">{provider.availability}</span>
                                </div>
                                <div className="mt-3 text-sm text-slate-500 flex items-center">
                                  <span className="mr-2">📍</span> {provider.address}
                                </div>
                                <div className="mt-1 text-sm text-slate-500 flex items-center">
                                  <span className="mr-2">📞</span> {provider.phone}
                                </div>
                              </div>
                              <button className="bg-white border-2 border-violet-100 text-violet-600 px-6 py-2 rounded-lg font-semibold hover:bg-violet-50 transition-colors whitespace-nowrap w-full md:w-auto">
                                Book Appointment
                              </button>
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  )}

                  {/* Medication Checker */}
                  {activeFeature === 'medication' && (
                    <div className="space-y-6">
                      <div className="bg-rose-50/50 p-6 rounded-2xl border border-rose-100">
                        <h3 className="font-bold text-2xl text-slate-800 mb-4 flex items-center">
                          <span className="text-4xl mr-4 bg-white p-2 rounded-xl shadow-sm">💊</span>
                          Medication Interaction Checker
                        </h3>
                        
                        <div className="space-y-4">
                          <div>
                            <label className="block text-sm font-medium text-slate-600 mb-2">Current Medications (comma separated)</label>
                            <input
                              type="text"
                              value={currentMeds}
                              onChange={(e) => setCurrentMeds(e.target.value)}
                              placeholder="e.g. Metformin, Aspirin"
                              className="w-full px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-rose-100 focus:border-rose-500"
                            />
                          </div>
                          <div>
                            <label className="block text-sm font-medium text-slate-600 mb-2">Proposed Treatment</label>
                            <input
                              type="text"
                              value={proposedMed}
                              onChange={(e) => setProposedMed(e.target.value)}
                              placeholder="e.g. Ibuprofen"
                              className="w-full px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-rose-100 focus:border-rose-500"
                            />
                          </div>
                          <button
                            onClick={handleMedicationCheck}
                            disabled={loading}
                            className="w-full bg-rose-600 text-white py-3 rounded-xl font-semibold hover:bg-rose-700 hover:shadow-lg transition-all disabled:opacity-50"
                          >
                            {loading ? 'Checking...' : 'Check Interactions'}
                          </button>
                        </div>
                      </div>
                      
                      {loading && <GeminiLoadingAnimation message="Checking medication interactions..." />}
                      
                      {result && !loading && (
                        <div className={`p-6 rounded-2xl border animate-in fade-in slide-in-from-bottom-4 duration-500 ${
                          result.risk_level === 'Major' ? 'bg-red-50 border-red-200' :
                          result.risk_level === 'Moderate' ? 'bg-orange-50 border-orange-200' :
                          'bg-green-50 border-green-200'
                        }`}>
                          <div className="flex items-center gap-4 mb-4">
                            <div className={`p-3 rounded-full ${
                              result.risk_level === 'Major' ? 'bg-red-100 text-red-600' :
                              result.risk_level === 'Moderate' ? 'bg-orange-100 text-orange-600' :
                              'bg-green-100 text-green-600'
                            }`}>
                              <span className="text-2xl">
                                {result.risk_level === 'Major' ? '⚠️' :
                                 result.risk_level === 'Moderate' ? '✋' : '✅'}
                              </span>
                            </div>
                            <div>
                              <h4 className={`text-xl font-bold ${
                                result.risk_level === 'Major' ? 'text-red-800' :
                                result.risk_level === 'Moderate' ? 'text-orange-800' :
                                'text-green-800'
                              }`}>
                                {result.risk_level} Risk Detected
                              </h4>
                              <p className="text-slate-600">{result.summary}</p>
                            </div>
                          </div>
                          
                          {result.interactions.length > 0 && (
                            <div className="space-y-3 mt-4">
                              {result.interactions.map((interaction, i) => (
                                <div key={i} className="bg-white/60 p-4 rounded-lg border border-slate-100">
                                  <div className="font-semibold text-slate-800 mb-1">
                                    {interaction.med1} + {interaction.med2}
                                  </div>
                                  <p className="text-sm text-slate-600">{interaction.description}</p>
                                </div>
                              ))}
                            </div>
                          )}
                          
                          <div className="mt-4 pt-4 border-t border-slate-200/50">
                            <div className="font-semibold text-slate-800 mb-2">Recommendation:</div>
                            <p className="text-slate-700">{result.recommendation}</p>
                          </div>
                        </div>
                      )}
                    </div>
                  )}

                  {/* Nutrition Plan */}
                  {activeFeature === 'nutrition' && (
                    <div className="space-y-6">
                      <div className="bg-amber-50/50 p-6 rounded-2xl border border-amber-100">
                        <div className="flex justify-between items-center mb-6">
                          <h3 className="font-bold text-2xl text-slate-800 flex items-center">
                            <span className="text-4xl mr-4 bg-white p-2 rounded-xl shadow-sm">🥗</span>
                            Nutrition Advisor
                          </h3>
                          <button
                            onClick={handleNutritionPlan}
                            disabled={loading || !diagnosisResult?.condition}
                            className="bg-amber-500 text-white px-6 py-2 rounded-xl font-semibold hover:bg-amber-600 transition-all disabled:opacity-50"
                          >
                            {loading ? 'Generating...' : 'Generate Plan'}
                          </button>
                        </div>
                        
                        {!diagnosisResult?.condition && (
                          <div className="flex items-center p-4 bg-amber-100 text-amber-800 rounded-xl">
                            <span className="text-2xl mr-3">⚠️</span>
                            Please complete a diagnosis first to get personalized recommendations.
                          </div>
                        )}
                      </div>
                      
                      {loading && <GeminiLoadingAnimation message="Creating your personalized nutrition plan..." />}
                      
                          {result && !loading && (
                        <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                            <div className="bg-green-50 p-6 rounded-2xl border border-green-100">
                              <h4 className="font-bold text-lg text-green-800 mb-4 flex items-center">
                                <span className="mr-2">✅</span> Foods to Eat
                              </h4>
                              <div className="grid gap-3">
                                {result.foods_to_eat && result.foods_to_eat.slice(0, 6).map((food, i) => (
                                  <div key={i} className="bg-white p-3 rounded-lg shadow-sm flex items-center">
                                    <span className="mr-2 text-xl">🥦</span>
                                    <span className="text-slate-700 font-medium">
                                      {typeof food === 'object' && food.food ? food.food : food}
                                    </span>
                                  </div>
                                ))}
                              </div>
                            </div>
                            
                            <div className="bg-red-50 p-6 rounded-2xl border border-red-100">
                              <h4 className="font-bold text-lg text-red-800 mb-4 flex items-center">
                                <span className="mr-2">❌</span> Foods to Avoid
                              </h4>
                              <div className="grid gap-3">
                                {result.foods_to_avoid && result.foods_to_avoid.slice(0, 6).map((food, i) => (
                                  <div key={i} className="bg-white p-3 rounded-lg shadow-sm flex items-center">
                                    <span className="mr-2 text-xl">🍩</span>
                                    <span className="text-slate-700 font-medium">
                                      {typeof food === 'object' && food.food ? food.food : food}
                                    </span>
                                  </div>
                                ))}
                              </div>
                            </div>
                          </div>
                          
                          {result.meal_plan && (
                            <div className="bg-blue-50 p-6 rounded-2xl border border-blue-100">
                              <h4 className="font-bold text-lg text-blue-800 mb-4">Daily Meal Plan</h4>
                              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                                <div className="bg-white p-4 rounded-xl shadow-sm">
                                  <div className="text-xs font-bold text-blue-500 uppercase mb-2">Breakfast</div>
                                  <p className="text-slate-700">{result.meal_plan.breakfast}</p>
                                </div>
                                <div className="bg-white p-4 rounded-xl shadow-sm">
                                  <div className="text-xs font-bold text-blue-500 uppercase mb-2">Lunch</div>
                                  <p className="text-slate-700">{result.meal_plan.lunch}</p>
                                </div>
                                <div className="bg-white p-4 rounded-xl shadow-sm">
                                  <div className="text-xs font-bold text-blue-500 uppercase mb-2">Dinner</div>
                                  <p className="text-slate-700">{result.meal_plan.dinner}</p>
                                </div>
                              </div>
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  )}

                  {/* Home Remedies Feature */}
                  {activeFeature === 'remedies' && (
                    <div className="space-y-6">
                      <div className="bg-cyan-50/50 p-6 rounded-2xl border border-cyan-100">
                        <div className="flex justify-between items-center mb-6">
                          <h3 className="font-bold text-2xl text-slate-800 flex items-center">
                            <span className="text-4xl mr-4 bg-white p-2 rounded-xl shadow-sm">🏠</span>
                            Home Remedies
                          </h3>
                          <button
                            onClick={handleHomeRemedies}
                            disabled={loading || !diagnosisResult?.condition}
                            className="bg-cyan-600 text-white px-6 py-2 rounded-xl font-semibold hover:bg-cyan-700 transition-all disabled:opacity-50"
                          >
                            {loading ? 'Finding Remedies...' : 'Get Home Remedies'}
                          </button>
                        </div>
                        
                        {diagnosisResult?.condition ? (
                          <div className="bg-white/60 p-4 rounded-xl text-center border border-cyan-100">
                            <div className="text-sm text-slate-500 mb-1">Diagnosed Condition:</div>
                            <div className="text-xl font-bold text-cyan-800">{diagnosisResult.condition}</div>
                          </div>
                        ) : (
                          <div className="flex items-center p-4 bg-amber-50 text-amber-800 rounded-xl border border-amber-100">
                            <span className="text-2xl mr-3">⚠️</span>
                            Please complete a diagnosis first.
                          </div>
                        )}
                      </div>
                      
                      {loading && <GeminiLoadingAnimation message="Finding natural and Ayurvedic remedies..." />}
                      
                      {result && result.remedies && !loading && (
                        <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                            {/* Natural Remedies - Now spans full width in 2 columns */}
                            {result.remedies.natural_remedies && result.remedies.natural_remedies.map((remedy, i) => (
                              <div key={i} className="bg-white border border-slate-200 p-5 rounded-xl shadow-sm">
                                <div className="flex items-start mb-3">
                                  <span className="text-2xl mr-3">🌿</span>
                                  <div className="flex-1">
                                    <div className="font-bold text-teal-700 mb-2">{remedy.remedy}</div>
                                    <p className="text-sm text-slate-600 mb-3">{remedy.evidence || remedy.method}</p>
                                  </div>
                                </div>
                                <div className="bg-slate-50 p-3 rounded-lg text-sm text-slate-700">
                                  <div className="font-semibold mb-1 text-xs uppercase text-slate-400">How to use:</div>
                                  <p className="text-xs">{remedy.method || remedy.ingredients}</p>
                                  <p className="text-xs mt-2"><strong>Frequency:</strong> {remedy.frequency}</p>
                                </div>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  )}

                  {/* Risk Calculator Feature */}
                  {activeFeature === 'risk' && (
                    <div className="space-y-6">
                      <div className="bg-gray-50 p-6 rounded-2xl border border-gray-200">
                        <h3 className="font-bold text-2xl text-slate-800 mb-6 flex items-center">
                          <span className="text-4xl mr-4 bg-white p-2 rounded-xl shadow-sm">📊</span>
                          Health Risk Calculator
                        </h3>
                        
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                          <div>
                            <label className="block text-sm font-medium text-slate-600 mb-2">Age & Gender</label>
                            <div className="flex gap-4">
                              <input
                                type="number"
                                value={riskAge}
                                onChange={(e) => setRiskAge(e.target.value)}
                                placeholder="Age"
                                className="w-full px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-indigo-100 focus:border-indigo-500"
                              />
                              <select
                                value={riskGender}
                                onChange={(e) => setRiskGender(e.target.value)}
                                className="w-full px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-indigo-100 focus:border-indigo-500"
                              >
                                <option value="male">Male</option>
                                <option value="female">Female</option>
                              </select>
                            </div>
                          </div>
                          
                          <div>
                            <label className="block text-sm font-medium text-slate-600 mb-2">Lifestyle Factors</label>
                            <div className="flex gap-4">
                              <input
                                type="number"
                                step="0.1"
                                value={riskBMI}
                                onChange={(e) => setRiskBMI(e.target.value)}
                                placeholder="BMI"
                                className="w-1/3 px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-indigo-100 focus:border-indigo-500"
                              />
                              <select
                                value={riskExercise}
                                onChange={(e) => setRiskExercise(e.target.value)}
                                className="w-2/3 px-4 py-3 border border-slate-200 rounded-xl focus:ring-4 focus:ring-indigo-100 focus:border-indigo-500"
                              >
                                <option value="none">No Exercise</option>
                                <option value="light">Light Activity</option>
                                <option value="moderate">Moderate</option>
                                <option value="high">High Activity</option>
                              </select>
                            </div>
                          </div>
                        </div>
                        
                        <div className="flex items-center justify-between">
                          <label className="flex items-center bg-white px-4 py-2 rounded-xl border border-slate-200 cursor-pointer hover:bg-slate-50 transition-colors">
                            <input
                              type="checkbox"
                              checked={riskSmoking}
                              onChange={(e) => setRiskSmoking(e.target.checked)}
                              className="w-5 h-5 text-indigo-600 border-slate-300 rounded focus:ring-indigo-500"
                            />
                            <span className="ml-3 text-slate-700 font-medium">I am a smoker</span>
                          </label>
                          
                          <button
                            onClick={handleRiskCalculation}
                            disabled={loading}
                            className="bg-indigo-600 text-white px-8 py-3 rounded-xl font-semibold hover:bg-indigo-700 hover:shadow-lg transition-all disabled:opacity-50"
                          >
                            {loading ? 'Calculating...' : 'Calculate Risks'}
                          </button>
                        </div>
                      </div>
                      
                      {result && (
                        <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
                          {/* Overall Score & Bio Age */}
                          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                            <div className="bg-gradient-to-br from-indigo-600 to-purple-700 p-6 rounded-2xl text-white text-center shadow-lg">
                              <div className="text-indigo-200 text-sm font-medium uppercase mb-2">Overall Score</div>
                              <div className="text-6xl font-bold mb-2">{result.overall_health_score}</div>
                              <div className="text-indigo-100 text-sm">out of 100</div>
                            </div>
                            
                            <div className="md:col-span-2 bg-white border border-slate-200 p-6 rounded-2xl shadow-sm flex items-center justify-around">
                              <div className="text-center">
                                <div className="text-slate-500 text-sm mb-1">Real Age</div>
                                <div className="text-3xl font-bold text-slate-800">{result.chronological_age}</div>
                              </div>
                              <div className="text-2xl text-slate-300">→</div>
                              <div className="text-center">
                                <div className="text-slate-500 text-sm mb-1">Biological Age</div>
                                <div className={`text-4xl font-bold ${
                                  result.age_difference > 0 ? 'text-red-500' : 'text-green-500'
                                }`}>
                                  {result.biological_age}
                                </div>
                                <div className={`text-xs font-bold mt-1 ${
                                  result.age_difference > 0 ? 'text-red-500' : 'text-green-500'
                                }`}>
                                  {result.age_difference > 0 ? `+${result.age_difference.toFixed(1)} Years` : `${result.age_difference.toFixed(1)} Years`}
                                </div>
                              </div>
                            </div>
                          </div>
                          
                          {/* Projections */}
                          {result.ten_year_projection && (
                            <div className="bg-slate-800 text-white p-6 rounded-2xl shadow-md">
                              <h4 className="font-bold text-lg mb-4 flex items-center">
                                <span className="mr-2">🔮</span> 10-Year Health Projection
                              </h4>
                              <div className="grid grid-cols-2 gap-8">
                                <div>
                                  <div className="text-slate-400 text-xs uppercase mb-1">Heart Disease Risk</div>
                                  <div className="w-full bg-slate-700 rounded-full h-4 mb-2 overflow-hidden">
                                    <div className="bg-rose-500 h-4 rounded-full" style={{width: `${Math.min(result.ten_year_projection.cardiovascular_event_risk, 100)}%`}}></div>
                                  </div>
                                  <div className="text-right text-rose-400 font-bold">{result.ten_year_projection.cardiovascular_event_risk}%</div>
                                </div>
                                <div>
                                  <div className="text-slate-400 text-xs uppercase mb-1">Diabetes Risk</div>
                                  <div className="w-full bg-slate-700 rounded-full h-4 mb-2 overflow-hidden">
                                    <div className="bg-amber-500 h-4 rounded-full" style={{width: `${Math.min(result.ten_year_projection.diabetes_development_risk, 100)}%`}}></div>
                                  </div>
                                  <div className="text-right text-amber-400 font-bold">{result.ten_year_projection.diabetes_development_risk}%</div>
                                </div>
                              </div>
                            </div>
                          )}
                          
                          {/* Risk Cards */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            {Object.entries(result.risk_assessments || {}).map(([key, risk]) => (
                              <div key={key} className={`p-5 rounded-xl border-l-4 shadow-sm bg-white ${
                                risk.level === 'HIGH' ? 'border-red-500' :
                                risk.level === 'MODERATE' ? 'border-orange-500' :
                                'border-green-500'
                              }`}>
                                <div className="flex justify-between items-start mb-2">
                                  <h5 className="font-bold text-slate-800 capitalize">{key.replace('_', ' ')}</h5>
                                  <span className={`text-xs font-bold px-2 py-1 rounded uppercase ${
                                    risk.level === 'HIGH' ? 'bg-red-100 text-red-700' :
                                    risk.level === 'MODERATE' ? 'bg-orange-100 text-orange-700' :
                                    'bg-green-100 text-green-700'
                                  }`}>
                                    {risk.level}
                                  </span>
                                </div>
                                <div className="text-sm text-slate-600">
                                  {risk.risk_factors && risk.risk_factors.length > 0 ? (
                                    <ul className="list-disc list-inside">
                                      {risk.risk_factors.map((f, i) => <li key={i}>{f}</li>)}
                                    </ul>
                                  ) : (
                                    <span className="text-green-600 italic">No major risk factors detected</span>
                                  )}
                                </div>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default AdvancedFeaturesDashboard;