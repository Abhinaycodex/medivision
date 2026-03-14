import React, { useState } from 'react';

function Profile({ user, onClose, onUpdateProfile, onLogout }) {
  const [isEditing, setIsEditing] = useState(false);
  const [formData, setFormData] = useState({
    name: user.name,
    email: user.email,
    currentPassword: '',
    newPassword: '',
    confirmNewPassword: ''
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    // Verify current password
    if (formData.currentPassword !== user.password) {
      alert('Current password is incorrect!');
      return;
    }

    // If changing password, verify new passwords match
    if (formData.newPassword) {
      if (formData.newPassword !== formData.confirmNewPassword) {
        alert('New passwords do not match!');
        return;
      }
    }

    const updatedUser = {
      name: formData.name,
      email: formData.email,
      password: formData.newPassword || user.password
    };

    localStorage.setItem('MediVisionUser', JSON.stringify(updatedUser));
    onUpdateProfile(updatedUser);
    setIsEditing(false);
    alert('Profile updated successfully!');
  };

  return (
    <div 
      className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[150] flex items-center justify-center p-4"
      onClick={onClose}
    >
      <div 
        className="bg-gradient-to-br from-teal-50 to-white rounded-3xl shadow-2xl max-w-md w-full p-6 relative max-h-[80vh] overflow-y-auto"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Close Button */}
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-gray-400 hover:text-gray-600 transition-colors"
        >
          <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>

        {/* Header */}
        <div className="text-center mb-8">
          <div className="w-24 h-24 bg-gradient-to-br from-teal-500 to-teal-600 rounded-full mx-auto mb-4 flex items-center justify-center">
            <span className="font-montserrat font-bold text-4xl text-white">
              {user.name.charAt(0).toUpperCase()}
            </span>
          </div>
          <h2 className="font-montserrat font-bold text-3xl text-teal-700 mb-2">
            {isEditing ? 'Edit Profile' : 'My Profile'}
          </h2>
          <p className="font-inter text-gray-600">
            {user.email}
          </p>
        </div>

        {!isEditing ? (
          // View Mode
          <div className="space-y-6">
            <div className="bg-white rounded-2xl p-6 shadow-sm">
              <h3 className="font-poppins font-semibold text-gray-700 mb-4">Account Information</h3>
              <div className="space-y-3">
                <div>
                  <label className="font-inter text-sm text-gray-500">Full Name</label>
                  <p className="font-poppins text-lg text-gray-800">{user.name}</p>
                </div>
                <div>
                  <label className="font-inter text-sm text-gray-500">Email Address</label>
                  <p className="font-poppins text-lg text-gray-800">{user.email}</p>
                </div>
              </div>
            </div>

            <div className="flex gap-3">
              <button
                onClick={() => setIsEditing(true)}
                className="flex-1 bg-gradient-to-r from-teal-600 to-teal-500 text-white font-poppins font-semibold py-3 rounded-xl hover:from-teal-700 hover:to-teal-600 transition-all shadow-lg"
              >
                Edit Profile
              </button>
              <button
                onClick={onLogout}
                className="flex-1 bg-red-500 text-white font-poppins font-semibold py-3 rounded-xl hover:bg-red-600 transition-all shadow-lg"
              >
                Logout
              </button>
            </div>
          </div>
        ) : (
          // Edit Mode
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                Full Name
              </label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleChange}
                required
                className="w-full px-4 py-3 rounded-xl border border-gray-300 focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all"
              />
            </div>

            <div>
              <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                Email Address
              </label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                required
                className="w-full px-4 py-3 rounded-xl border border-gray-300 focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all"
              />
            </div>

            <div className="border-t pt-4 mt-6">
              <h4 className="font-poppins font-semibold text-gray-700 mb-4">Change Password (Optional)</h4>
              
              <div className="space-y-4">
                <div>
                  <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                    Current Password *
                  </label>
                  <input
                    type="password"
                    name="currentPassword"
                    value={formData.currentPassword}
                    onChange={handleChange}
                    required
                    className="w-full px-4 py-3 rounded-xl border border-gray-300 focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all"
                    placeholder="Required to save changes"
                  />
                </div>

                <div>
                  <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                    New Password
                  </label>
                  <input
                    type="password"
                    name="newPassword"
                    value={formData.newPassword}
                    onChange={handleChange}
                    className="w-full px-4 py-3 rounded-xl border border-gray-300 focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all"
                    placeholder="Leave blank to keep current"
                  />
                </div>

                {formData.newPassword && (
                  <div>
                    <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                      Confirm New Password
                    </label>
                    <input
                      type="password"
                      name="confirmNewPassword"
                      value={formData.confirmNewPassword}
                      onChange={handleChange}
                      required={formData.newPassword !== ''}
                      className="w-full px-4 py-3 rounded-xl border border-gray-300 focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all"
                    />
                  </div>
                )}
              </div>
            </div>

            <div className="flex gap-3 pt-4">
              <button
                type="button"
                onClick={() => setIsEditing(false)}
                className="flex-1 bg-gray-200 text-gray-700 font-poppins font-semibold py-3 rounded-xl hover:bg-gray-300 transition-all"
              >
                Cancel
              </button>
              <button
                type="submit"
                className="flex-1 bg-gradient-to-r from-teal-600 to-teal-500 text-white font-poppins font-semibold py-3 rounded-xl hover:from-teal-700 hover:to-teal-600 transition-all shadow-lg"
              >
                Save Changes
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
}

export default Profile;
