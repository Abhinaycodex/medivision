import React, { useState, useEffect } from 'react';

function PatientManagement({ onClose, selectedPatient, onSelectPatient, user }) {
  const [patients, setPatients] = useState([]);
  const [isAdding, setIsAdding] = useState(false);
  const [editingId, setEditingId] = useState(null);
  const [formData, setFormData] = useState({
    name: '',
    age: '',
    gender: '',
    contact: '',
    email: ''
  });

  useEffect(() => {
    if (!user) return;
    const patientsKey = `MediVisionPatients_${user.email}`;
    const storedPatients = localStorage.getItem(patientsKey);
    if (storedPatients) {
      const loadedPatients = JSON.parse(storedPatients);
      setPatients(loadedPatients);
      
      // Auto-select if only one patient exists
      if (loadedPatients.length === 1 && onSelectPatient && !selectedPatient) {
        onSelectPatient(loadedPatients[0]);
      }
    }
  }, [user, onSelectPatient, selectedPatient]);

  const savePatients = (updatedPatients) => {
    if (!user) return;
    const patientsKey = `MediVisionPatients_${user.email}`;
    localStorage.setItem(patientsKey, JSON.stringify(updatedPatients));
    setPatients(updatedPatients);
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (editingId) {
      // Update existing patient
      const updatedPatients = patients.map(patient =>
        patient.id === editingId ? { ...patient, ...formData } : patient
      );
      savePatients(updatedPatients);
      setEditingId(null);
    } else {
      // Add new patient
      const newPatient = {
        id: Date.now(),
        ...formData,
        createdAt: new Date().toISOString(),
        diagnoses: []
      };
      savePatients([...patients, newPatient]);
      setIsAdding(false);
    }
    
    setFormData({ name: '', age: '', gender: '', contact: '', email: '' });
  };

  const handleEdit = (patient) => {
    setEditingId(patient.id);
    setFormData({
      name: patient.name,
      age: patient.age,
      gender: patient.gender,
      contact: patient.contact,
      email: patient.email
    });
    setIsAdding(true);
  };

  const handleDelete = (id) => {
    if (window.confirm('Are you sure you want to delete this patient? All associated diagnoses will be removed.')) {
      const updatedPatients = patients.filter(patient => patient.id !== id);
      savePatients(updatedPatients);
    }
  };

  const cancelForm = () => {
    setIsAdding(false);
    setEditingId(null);
    setFormData({ name: '', age: '', gender: '', contact: '', email: '' });
  };

  return (
    <div 
      className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[150] flex items-center justify-center p-4"
      onClick={onClose}
    >
      <div 
        className="bg-gradient-to-br from-teal-50 to-white rounded-3xl shadow-2xl max-w-4xl w-full p-8 relative max-h-[85vh] overflow-y-auto"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Close Button */}
        <button
          onClick={onClose}
          className="absolute top-6 right-6 text-gray-400 hover:text-gray-600 transition-colors"
        >
          <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>

        {/* Header */}
        <div className="text-center mb-8">
          <div className="w-20 h-20 bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac] rounded-full mx-auto mb-4 flex items-center justify-center">
            <svg className="w-10 h-10 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
          </div>
          <h2 className="font-poppins text-3xl font-bold text-[#2c7a7b] mb-2">Patient Management</h2>
          <p className="font-inter text-gray-600">Add, edit, and manage your patients</p>
        </div>

        {/* Add Patient Button */}
        {!isAdding && (
          <button
            onClick={() => setIsAdding(true)}
            className="w-full mb-6 bg-gradient-to-r from-[#2c7a7b] to-[#38b2ac] text-white font-poppins font-semibold py-3 px-6 rounded-xl hover:shadow-lg transition-all duration-300 transform hover:scale-105 active:scale-95 flex items-center justify-center gap-2"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
            </svg>
            Add New Patient
          </button>
        )}

        {/* Add/Edit Patient Form */}
        {isAdding && (
          <div className="mb-6 bg-white rounded-xl shadow-lg p-6 border-2 border-[#2c7a7b]/20">
            <h3 className="font-poppins text-xl font-bold text-[#2c7a7b] mb-4">
              {editingId ? 'Edit Patient' : 'Add New Patient'}
            </h3>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block font-inter text-sm font-medium text-gray-700 mb-1">
                    Full Name *
                  </label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    required
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                    placeholder="John Doe"
                  />
                </div>
                <div>
                  <label className="block font-inter text-sm font-medium text-gray-700 mb-1">
                    Age *
                  </label>
                  <input
                    type="number"
                    name="age"
                    value={formData.age}
                    onChange={handleChange}
                    required
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                    placeholder="25"
                  />
                </div>
              </div>

              <div>
                <label className="block font-inter text-sm font-medium text-gray-700 mb-1">
                  Gender *
                </label>
                <select
                  name="gender"
                  value={formData.gender}
                  onChange={handleChange}
                  required
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                >
                  <option value="">Select Gender</option>
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                  <option value="Other">Other</option>
                </select>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block font-inter text-sm font-medium text-gray-700 mb-1">
                    Contact Number
                  </label>
                  <input
                    type="tel"
                    name="contact"
                    value={formData.contact}
                    onChange={handleChange}
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                    placeholder="+1 (555) 123-4567"
                  />
                </div>
                <div>
                  <label className="block font-inter text-sm font-medium text-gray-700 mb-1">
                    Email
                  </label>
                  <input
                    type="email"
                    name="email"
                    value={formData.email}
                    onChange={handleChange}
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                    placeholder="john@example.com"
                  />
                </div>
              </div>

              <div className="flex gap-3 pt-2">
                <button
                  type="submit"
                  className="flex-1 bg-gradient-to-r from-[#2c7a7b] to-[#38b2ac] text-white font-poppins font-semibold py-2 px-6 rounded-lg hover:shadow-lg transition-all duration-300"
                >
                  {editingId ? 'Update Patient' : 'Add Patient'}
                </button>
                <button
                  type="button"
                  onClick={cancelForm}
                  className="flex-1 bg-gray-200 text-gray-700 font-poppins font-semibold py-2 px-6 rounded-lg hover:bg-gray-300 transition-all duration-300"
                >
                  Cancel
                </button>
              </div>
            </form>
          </div>
        )}

        {/* Patients List */}
        <div className="space-y-3">
          <h3 className="font-poppins text-lg font-bold text-gray-800 mb-3">
            All Patients ({patients.length})
          </h3>
          
          {patients.length === 0 ? (
            <div className="text-center py-12 text-gray-400">
              <svg className="w-16 h-16 mx-auto mb-4 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
              </svg>
              <p className="font-inter">No patients added yet. Click "Add New Patient" to get started.</p>
            </div>
          ) : (
            <div className="space-y-2 max-h-96 overflow-y-auto">
              {patients.map((patient) => (
                <div
                  key={patient.id}
                  className={`bg-white rounded-lg shadow-md p-4 hover:shadow-lg transition-all duration-300 border-2 cursor-pointer ${
                    selectedPatient?.id === patient.id 
                      ? 'border-[#2c7a7b] bg-teal-50/30' 
                      : 'border-gray-100'
                  }`}
                  onClick={() => {
                    if (onSelectPatient) {
                      onSelectPatient(patient);
                    }
                  }}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-4 flex-1">
                      <div className={`w-12 h-12 rounded-full flex items-center justify-center text-white font-poppins font-bold text-lg ${
                        selectedPatient?.id === patient.id
                          ? 'bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac] ring-2 ring-[#2c7a7b] ring-offset-2'
                          : 'bg-gradient-to-br from-[#2c7a7b] to-[#38b2ac]'
                      }`}>
                        {patient.name.charAt(0).toUpperCase()}
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-2">
                          <h4 className="font-poppins font-semibold text-gray-800">{patient.name}</h4>
                          {selectedPatient?.id === patient.id && (
                            <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-semibold bg-[#2c7a7b] text-white">
                              Selected
                            </span>
                          )}
                        </div>
                        <p className="font-inter text-sm text-gray-600">
                          {patient.age} years • {patient.gender}
                          {patient.contact && ` • ${patient.contact}`}
                        </p>
                        {patient.email && (
                          <p className="font-inter text-xs text-gray-500">{patient.email}</p>
                        )}
                        <p className="font-inter text-xs text-gray-400 mt-1">
                          {patient.diagnoses?.length || 0} diagnosis records
                        </p>
                      </div>
                    </div>
                    <div className="flex gap-2">
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          handleEdit(patient);
                        }}
                        className="p-2 text-[#2c7a7b] hover:bg-teal-50 rounded-lg transition-all"
                        title="Edit"
                      >
                        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                        </svg>
                      </button>
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          handleDelete(patient.id);
                        }}
                        className="p-2 text-red-500 hover:bg-red-50 rounded-lg transition-all"
                        title="Delete"
                      >
                        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default PatientManagement;
