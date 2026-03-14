import React, { useState, useEffect } from 'react';

function History({ onNavigate, user }) {
  const [diagnosisHistory, setDiagnosisHistory] = useState([]);
  const [filteredHistory, setFilteredHistory] = useState([]);
  const [filterType, setFilterType] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    // Load diagnosis history from localStorage (no login required)
    const historyKey = 'MediVisionDiagnosisHistory';
    const storedHistory = localStorage.getItem(historyKey);
    if (storedHistory) {
      const history = JSON.parse(storedHistory);
      setDiagnosisHistory(history);
      setFilteredHistory(history);
    }
  }, []);

  // Apply filters when filterType or searchQuery changes
  useEffect(() => {
    let filtered = [...diagnosisHistory];
    
    // Filter by type
    if (filterType !== 'all') {
      filtered = filtered.filter(d => d.type === filterType);
    }
    
    // Filter by search query
    if (searchQuery.trim()) {
      filtered = filtered.filter(d => 
        d.patientName.toLowerCase().includes(searchQuery.toLowerCase()) ||
        d.condition?.toLowerCase().includes(searchQuery.toLowerCase()) ||
        d.result?.toLowerCase().includes(searchQuery.toLowerCase())
      );
    }
    
    setFilteredHistory(filtered);
  }, [filterType, searchQuery, diagnosisHistory]);

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getTypeColor = (type) => {
    switch (type) {
      case 'skin':
        return 'bg-teal-100 text-teal-700';
      case 'teeth':
        return 'bg-blue-100 text-blue-700';
      case 'hair':
        return 'bg-emerald-100 text-emerald-700';
      default:
        return 'bg-gray-100 text-gray-700';
    }
  };

  const getTotalDiagnoses = () => {
    return diagnosisHistory.length;
  };

  const getUniquePatients = () => {
    const uniqueNames = new Set(diagnosisHistory.map(d => d.patientName));
    return uniqueNames.size;
  };

  const getThisMonthCount = () => {
    const now = new Date();
    return diagnosisHistory.filter(d => {
      const diagDate = new Date(d.date);
      return diagDate.getMonth() === now.getMonth() && diagDate.getFullYear() === now.getFullYear();
    }).length;
  };

  const handleDeleteDiagnosis = (diagnosisId) => {
    if (confirm('Are you sure you want to delete this diagnosis record?')) {
      const historyKey = 'MediVisionDiagnosisHistory';
      const updatedHistory = diagnosisHistory.filter(d => d.id !== diagnosisId);
      localStorage.setItem(historyKey, JSON.stringify(updatedHistory));
      setDiagnosisHistory(updatedHistory);
    }
  };

  const handleClearAllHistory = () => {
    if (confirm('Are you sure you want to clear all diagnosis history? This action cannot be undone.')) {
      const historyKey = 'MediVisionDiagnosisHistory';
      localStorage.removeItem(historyKey);
      setDiagnosisHistory([]);
      setFilteredHistory([]);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-white">
      {/* Header Section */}
      <div className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] py-12 md:py-16 lg:py-20 px-4 md:px-8">
        <div className="max-w-6xl mx-auto text-center">
          <h1 className="font-poppins text-3xl md:text-4xl lg:text-5xl font-bold text-white mb-4 md:mb-6">Diagnosis History</h1>
          <p className="font-inter text-base md:text-lg lg:text-xl text-white/90 max-w-3xl mx-auto">
            View and manage all your diagnosis records - no sign up required
          </p>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-7xl mx-auto px-4 md:px-8 py-8 md:py-12">
        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 md:gap-6 mb-6 md:mb-8">
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="font-inter text-sm text-gray-600 mb-1">Unique Patients</p>
                <p className="font-poppins text-3xl font-bold text-[#2c7a7b]">{getUniquePatients()}</p>
              </div>
              <div className="w-12 h-12 bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac] rounded-full flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
                </svg>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="font-inter text-sm text-gray-600 mb-1">Total Diagnoses</p>
                <p className="font-poppins text-3xl font-bold text-[#2c7a7b]">{getTotalDiagnoses()}</p>
              </div>
              <div className="w-12 h-12 bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac] rounded-full flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="font-inter text-sm text-gray-600 mb-1">This Month</p>
                <p className="font-poppins text-3xl font-bold text-[#2c7a7b]">{getThisMonthCount()}</p>
              </div>
              <div className="w-12 h-12 bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac] rounded-full flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
              </div>
            </div>
          </div>
        </div>

        {/* Filters and Search */}
        <div className="bg-white rounded-xl shadow-lg p-4 md:p-6 border border-gray-100 mb-6">
          <div className="flex flex-col md:flex-row gap-4 items-center">
            {/* Search Bar */}
            <div className="flex-1 w-full">
              <div className="relative">
                <input
                  type="text"
                  placeholder="Search by patient name or condition..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="w-full px-4 py-3 pr-10 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent font-inter text-sm"
                />
                <svg className="absolute right-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                </svg>
              </div>
            </div>

            {/* Filter Buttons */}
            <div className="flex gap-2 w-full md:w-auto">
              <button
                onClick={() => setFilterType('all')}
                className={`flex-1 md:flex-none px-4 py-2 rounded-lg font-poppins font-semibold text-sm transition-all ${
                  filterType === 'all'
                    ? 'bg-gradient-to-r from-[#2c7a7b] to-[#38b2ac] text-white shadow-lg'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                All
              </button>
              <button
                onClick={() => setFilterType('skin')}
                className={`flex-1 md:flex-none px-4 py-2 rounded-lg font-poppins font-semibold text-sm transition-all ${
                  filterType === 'skin'
                    ? 'bg-teal-600 text-white shadow-lg'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                Skin
              </button>
              <button
                onClick={() => setFilterType('teeth')}
                className={`flex-1 md:flex-none px-4 py-2 rounded-lg font-poppins font-semibold text-sm transition-all ${
                  filterType === 'teeth'
                    ? 'bg-blue-600 text-white shadow-lg'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                Dental
              </button>
              <button
                onClick={() => setFilterType('hair')}
                className={`flex-1 md:flex-none px-4 py-2 rounded-lg font-poppins font-semibold text-sm transition-all ${
                  filterType === 'hair'
                    ? 'bg-emerald-600 text-white shadow-lg'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                Hair
              </button>
            </div>

            {/* Clear All Button */}
            {diagnosisHistory.length > 0 && (
              <button
                onClick={handleClearAllHistory}
                className="w-full md:w-auto px-4 py-2 rounded-lg font-poppins font-semibold text-sm bg-red-100 text-red-700 hover:bg-red-200 transition-all"
              >
                Clear All
              </button>
            )}
          </div>
        </div>

        {/* Diagnosis Cards */}
        <div className="space-y-4">
          {filteredHistory.length === 0 ? (
            <div className="bg-white rounded-xl shadow-lg p-12 text-center border border-gray-100">
              <svg className="w-16 h-16 mx-auto mb-4 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
              <p className="font-poppins text-lg text-gray-600 mb-2">No diagnosis records found</p>
              <p className="font-inter text-sm text-gray-500">
                {diagnosisHistory.length === 0 
                  ? 'Start by uploading an image for diagnosis' 
                  : 'Try adjusting your filters or search query'}
              </p>
              <button
                onClick={() => onNavigate('diagnosis')}
                className="mt-6 px-6 py-3 bg-gradient-to-r from-[#2c7a7b] to-[#38b2ac] text-white font-poppins font-semibold rounded-lg hover:shadow-lg transition-all"
              >
                Start New Diagnosis
              </button>
            </div>
          ) : (
            filteredHistory.map((diagnosis) => (
              <div
                key={diagnosis.id}
                className="bg-white rounded-xl shadow-lg p-6 border border-gray-100 hover:shadow-xl transition-all"
              >
                <div className="flex flex-col md:flex-row gap-6">
                  {/* Image */}
                  {diagnosis.image && (
                    <div className="flex-shrink-0">
                      <img
                        src={diagnosis.image}
                        alt="Diagnosis"
                        className="w-full md:w-32 h-32 rounded-lg object-cover border-2 border-gray-200 shadow-md cursor-pointer hover:scale-105 transition-transform"
                        onClick={() => window.open(diagnosis.image, '_blank')}
                      />
                    </div>
                  )}

                  {/* Content */}
                  <div className="flex-1">
                    {/* Header */}
                    <div className="flex flex-wrap items-start justify-between gap-3 mb-3">
                      <div>
                        <h3 className="font-poppins text-xl font-bold text-gray-800 mb-2">
                          {diagnosis.patientName}
                        </h3>
                        <div className="flex flex-wrap items-center gap-2">
                          <span className={`inline-block px-3 py-1 rounded-full text-xs font-poppins font-semibold ${getTypeColor(diagnosis.type)}`}>
                            {diagnosis.type.charAt(0).toUpperCase() + diagnosis.type.slice(1)} Diagnosis
                          </span>
                          {diagnosis.confidence && (
                            <span className="inline-block px-3 py-1 rounded-full text-xs font-poppins font-semibold bg-green-100 text-green-700">
                              {diagnosis.confidence}% Confidence
                            </span>
                          )}
                          {diagnosis.is_high_risk && (
                            <span className="inline-block px-3 py-1 rounded-full text-xs font-poppins font-semibold bg-red-100 text-red-700">
                              ⚠️ High Risk
                            </span>
                          )}
                        </div>
                      </div>
                      <button
                        onClick={() => handleDeleteDiagnosis(diagnosis.id)}
                        className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-all"
                        title="Delete record"
                      >
                        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </div>

                    {/* Date and Time */}
                    <p className="font-inter text-sm text-gray-500 mb-3 flex items-center gap-2">
                      <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                      </svg>
                      {formatDate(diagnosis.date)}
                    </p>

                    {/* Condition */}
                    {diagnosis.condition && (
                      <div className="bg-gradient-to-r from-blue-50 to-teal-50 rounded-lg p-4 mb-3">
                        <h4 className="font-poppins font-semibold text-gray-800 text-sm mb-1">Detected Condition:</h4>
                        <p className="font-inter text-gray-700 text-base">{diagnosis.condition}</p>
                      </div>
                    )}

                    {/* Result */}
                    {diagnosis.result && (
                      <div className="bg-gray-50 rounded-lg p-4">
                        <h4 className="font-poppins font-semibold text-gray-800 mb-2 flex items-center gap-2">
                          <svg className="w-4 h-4 text-[#2c7a7b]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                          </svg>
                          Analysis Report:
                        </h4>
                        <p className="font-inter text-sm text-gray-600 leading-relaxed">{diagnosis.result}</p>
                      </div>
                    )}

                    {/* Top Predictions */}
                    {diagnosis.all_predictions && diagnosis.all_predictions.length > 0 && (
                      <div className="mt-3">
                        <h4 className="font-poppins font-semibold text-gray-800 text-sm mb-2">Top Predictions:</h4>
                        <div className="space-y-2">
                          {diagnosis.all_predictions.slice(0, 3).map((pred, idx) => (
                            <div key={idx} className="flex items-center gap-3">
                              <span className="font-inter text-xs text-gray-500 w-6">{idx + 1}.</span>
                              <div className="flex-1 bg-gray-100 rounded-full h-2">
                                <div
                                  className="bg-gradient-to-r from-[#2c7a7b] to-[#38b2ac] h-full rounded-full"
                                  style={{ width: `${pred.confidence * 100}%` }}
                                ></div>
                              </div>
                              <span className="font-inter text-xs text-gray-700 min-w-[100px]">{pred.condition}</span>
                              <span className="font-poppins text-xs font-semibold text-gray-800 min-w-[40px]">
                                {Math.round(pred.confidence * 100)}%
                              </span>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}

export default History;
