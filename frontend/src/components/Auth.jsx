import React, { useState } from 'react';

function Auth({ onClose, onLogin }) {
  const [isSignUp, setIsSignUp] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: ''
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (isSignUp) {
      if (formData.password !== formData.confirmPassword) {
        alert('Passwords do not match!');
        return;
      }
      // Store user data in localStorage
      const userData = {
        name: formData.name,
        email: formData.email,
        password: formData.password
      };
      localStorage.setItem('MediVisionUser', JSON.stringify(userData));
      alert('Account created successfully!');
      onLogin(userData);
      onClose();
    } else {
      // Login
      const storedUser = localStorage.getItem('MediVisionUser');
      if (storedUser) {
        const user = JSON.parse(storedUser);
        if (user.email === formData.email && user.password === formData.password) {
          onLogin(user);
          onClose();
        } else {
          alert('Invalid email or password!');
        }
      } else {
        alert('No account found. Please sign up first.');
      }
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  // Get first letter of name or email for avatar
  const getInitial = () => {
    if (formData.name) return formData.name.charAt(0).toUpperCase();
    if (formData.email) return formData.email.charAt(0).toUpperCase();
    return 'U';
  };

  return (
    <div 
      className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[150] flex items-center justify-center p-4"
      onClick={onClose}
    >
      <div 
        className="bg-white rounded-3xl shadow-2xl max-w-md w-full max-h-[90vh] flex flex-col relative overflow-hidden"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Close Button */}
        <button
          onClick={onClose}
          className="absolute top-6 right-6 text-gray-400 hover:text-gray-600 transition-colors z-10"
        >
          <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>

        {/* Scrollable Content */}
        <div className="overflow-y-auto flex-1 px-8 py-10">
          {/* Avatar and Header */}
          <div className="text-center mb-8">
            {/* Circular Avatar */}
            <div className="w-24 h-24 bg-teal-500 rounded-full mx-auto mb-4 flex items-center justify-center">
              <span className="text-white text-4xl font-bold font-poppins">
                {getInitial()}
              </span>
            </div>
            
            {/* Title */}
            <h2 className="font-poppins font-bold text-3xl text-teal-700 mb-2">
              {isSignUp ? 'Sign Up' : 'Sign In'}
            </h2>
            
            {/* Subtitle - show email if entered */}
            {formData.email && (
              <p className="font-inter text-sm text-gray-600">
                {formData.email}
              </p>
            )}
          </div>

          {/* Form */}
          <form onSubmit={handleSubmit} className="space-y-5">
            {isSignUp && (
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
                  className="w-full px-4 py-3.5 rounded-xl border border-gray-300 bg-gray-50 focus:bg-white focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all font-inter text-gray-700"
                  placeholder="Enter your full name"
                />
              </div>
            )}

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
                className="w-full px-4 py-3.5 rounded-xl border border-gray-300 bg-gray-50 focus:bg-white focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all font-inter text-gray-700"
                placeholder="Enter your email"
              />
            </div>

            <div>
              <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                Password
              </label>
              <input
                type="password"
                name="password"
                value={formData.password}
                onChange={handleChange}
                required
                className="w-full px-4 py-3.5 rounded-xl border border-gray-300 bg-gray-50 focus:bg-white focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all font-inter text-gray-700"
                placeholder={isSignUp ? "Create a password" : "Enter your password"}
              />
            </div>

            {isSignUp && (
              <div>
                <label className="font-poppins text-sm font-semibold text-gray-700 mb-2 block">
                  Confirm Password
                </label>
                <input
                  type="password"
                  name="confirmPassword"
                  value={formData.confirmPassword}
                  onChange={handleChange}
                  required
                  className="w-full px-4 py-3.5 rounded-xl border border-gray-300 bg-gray-50 focus:bg-white focus:border-teal-500 focus:ring-2 focus:ring-teal-200 outline-none transition-all font-inter text-gray-700"
                  placeholder="Confirm your password"
                />
              </div>
            )}

            {!isSignUp && (
              <div className="text-right">
                <button
                  type="button"
                  className="text-sm text-teal-600 hover:text-teal-700 font-poppins font-medium"
                >
                  Forgot Password?
                </button>
              </div>
            )}

            <button
              type="submit"
              className="w-full bg-teal-600 text-white font-poppins font-semibold py-3.5 rounded-xl hover:bg-teal-700 transition-all shadow-lg hover:shadow-xl mt-6"
            >
              {isSignUp ? 'Create Account' : 'Sign In'}
            </button>
          </form>

          {/* Toggle */}
          <div className="mt-8 text-center pb-4">
            <p className="font-inter text-sm text-gray-600">
              {isSignUp ? 'Already have an account?' : "Don't have an account?"}
              <button
                type="button"
                onClick={() => setIsSignUp(!isSignUp)}
                className="ml-2 text-teal-600 font-semibold hover:text-teal-700 transition-colors"
              >
                {isSignUp ? 'Sign In' : 'Sign Up'}
              </button>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Auth;
