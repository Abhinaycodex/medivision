import React, { useState } from 'react';

function Contact() {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: '',
    message: ''
  });

  const [openFaq, setOpenFaq] = useState(null);

  const faqs = [
    {
      question: "How accurate is MediVision AI diagnosis?",
      answer: "MediVision uses advanced AI algorithms trained on extensive medical datasets. However, it's important to note that our AI provides preliminary assessments and should not replace professional medical advice. We recommend consulting with a healthcare provider for any health concerns."
    },
    {
      question: "Is my medical data secure and private?",
      answer: "Yes, we take data security seriously. All uploaded images and personal information are encrypted and stored securely. We follow HIPAA compliance guidelines and never share your data with third parties without your explicit consent."
    },
    {
      question: "What types of conditions can MediVision detect?",
      answer: "MediVision can analyze skin conditions (rashes, moles, acne), dental issues (cavities, gum disease, discoloration), and hair/scalp conditions (hair loss, dandruff, scalp infections). Our AI is continuously learning and expanding its diagnostic capabilities."
    },
    {
      question: "How much does MediVision cost?",
      answer: "We offer a free tier with limited diagnoses per month. Premium plans start at $9.99/month for unlimited diagnoses and advanced features. Enterprise solutions are available for healthcare providers."
    },
    {
      question: "Can I use MediVision for children?",
      answer: "Yes, MediVision can be used for all ages. However, for users under 18, we require parental consent. Always consult a pediatrician for children's health concerns, as our AI is meant to supplement, not replace, professional care."
    },
    {
      question: "How long does it take to get results?",
      answer: "Most diagnoses are generated within seconds of uploading your image. Complex cases may take up to 1-2 minutes as our AI performs a thorough analysis."
    },
    {
      question: "What should I do if I disagree with the diagnosis?",
      answer: "Our AI provides preliminary assessments based on image analysis. If you have concerns or disagree with the results, we strongly recommend consulting with a qualified healthcare professional who can provide a comprehensive evaluation."
    },
    {
      question: "Can I share my results with my doctor?",
      answer: "Absolutely! You can download or share your diagnosis reports directly from your history. The reports include detailed analysis that can help facilitate conversations with your healthcare provider."
    }
  ];

  const toggleFaq = (index) => {
    setOpenFaq(openFaq === index ? null : index);
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    // Create mailto link with form data
    const subject = encodeURIComponent(formData.subject);
    const body = encodeURIComponent(
      `Name: ${formData.name}\nEmail: ${formData.email}\n\nMessage:\n${formData.message}`
    );
    const mailtoLink = `mailto:editslayer4@gmail.com?subject=${subject}&body=${body}`;
    
    // Open default email client
    window.location.href = mailtoLink;
    
    // Reset form
    setFormData({ name: '', email: '', subject: '', message: '' });
  };

  return (
    <div className="min-h-screen bg-white">
      {/* Hero Section */}
      <div className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] py-12 md:py-16 lg:py-20 px-4 md:px-8">
        <div className="max-w-6xl mx-auto text-center">
          <h1 className="font-poppins text-3xl md:text-4xl lg:text-5xl font-bold text-white mb-4 md:mb-6">Get In Touch</h1>
          <p className="font-inter text-base md:text-lg lg:text-xl text-white/90 max-w-3xl mx-auto">
            Have questions about MediVision? We're here to help. Reach out to us and we'll respond as soon as possible.
          </p>
        </div>
      </div>

      {/* Contact Content */}
      <div className="max-w-6xl mx-auto px-4 md:px-8 py-8 md:py-12 lg:py-16">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 md:gap-12">
          {/* Contact Form */}
          <div className="bg-white rounded-2xl shadow-xl p-6 md:p-8 border border-gray-100">
            <h2 className="font-poppins text-3xl font-bold text-[#2c7a7b] mb-6">Send Us a Message</h2>
            <form onSubmit={handleSubmit} className="space-y-6">
              <div>
                <label htmlFor="name" className="block font-inter text-sm font-medium text-gray-700 mb-2">
                  Your Name
                </label>
                <input
                  type="text"
                  id="name"
                  name="name"
                  value={formData.name}
                  onChange={handleChange}
                  required
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                  placeholder="John Doe"
                />
              </div>

              <div>
                <label htmlFor="email" className="block font-inter text-sm font-medium text-gray-700 mb-2">
                  Email Address
                </label>
                <input
                  type="email"
                  id="email"
                  name="email"
                  value={formData.email}
                  onChange={handleChange}
                  required
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                  placeholder="john@example.com"
                />
              </div>

              <div>
                <label htmlFor="subject" className="block font-inter text-sm font-medium text-gray-700 mb-2">
                  Subject
                </label>
                <input
                  type="text"
                  id="subject"
                  name="subject"
                  value={formData.subject}
                  onChange={handleChange}
                  required
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter"
                  placeholder="How can we help?"
                />
              </div>

              <div>
                <label htmlFor="message" className="block font-inter text-sm font-medium text-gray-700 mb-2">
                  Message
                </label>
                <textarea
                  id="message"
                  name="message"
                  value={formData.message}
                  onChange={handleChange}
                  required
                  rows="6"
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#2c7a7b] focus:border-transparent outline-none transition-all font-inter resize-none"
                  placeholder="Tell us more about your inquiry..."
                />
              </div>

              <button
                type="submit"
                className="w-full bg-gradient-to-r from-[#2c7a7b] to-[#38b2ac] text-white font-poppins font-semibold py-4 px-6 rounded-lg hover:shadow-lg transition-all duration-300 transform hover:scale-105 active:scale-95"
              >
                Send Message
              </button>
            </form>
          </div>

          {/* Contact Information */}
          <div className="space-y-8">
            <div className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] rounded-2xl shadow-xl p-8 text-white">
              <h2 className="font-poppins text-3xl font-bold mb-6">Contact Information</h2>
              <div className="space-y-6">
                <div className="flex items-start gap-4">
                  <div className="bg-white/20 rounded-full p-3">
                    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="font-poppins font-semibold mb-1">Email</h3>
                    <p className="font-inter text-white/90">support@MediVision.com</p>
                    <p className="font-inter text-white/90">info@MediVision.com</p>
                  </div>
                </div>

                <div className="flex items-start gap-4">
                  <div className="bg-white/20 rounded-full p-3">
                    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="font-poppins font-semibold mb-1">Phone</h3>
                    <p className="font-inter text-white/90">+91 98765 43210</p>
                    <p className="font-inter text-white/90">+91 87654 32109</p>
                  </div>
                </div>

                <div className="flex items-start gap-4">
                  <div className="bg-white/20 rounded-full p-3">
                    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="font-poppins font-semibold mb-1">Office</h3>
                    <p className="font-inter text-white/90">Block A-42, Connaught Place</p>
                    <p className="font-inter text-white/90">New Delhi, Delhi 110001</p>
                  </div>
                </div>

                <div className="flex items-start gap-4">
                  <div className="bg-white/20 rounded-full p-3">
                    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="font-poppins font-semibold mb-1">Business Hours</h3>
                    <p className="font-inter text-white/90">Monday - Friday: 9:00 AM - 6:00 PM</p>
                    <p className="font-inter text-white/90">Saturday - Sunday: Closed</p>
                  </div>
                </div>
              </div>
            </div>

            {/* FAQ Quick Links */}
            <div className="bg-white rounded-2xl shadow-xl p-8 border border-gray-100">
              <h3 className="font-poppins text-2xl font-bold text-[#2c7a7b] mb-4">Frequently Asked Questions</h3>
              <p className="font-inter text-gray-600 mb-6">
                Find answers to common questions about MediVision below.
              </p>
              <div className="space-y-3">
                {faqs.slice(0, 3).map((faq, index) => (
                  <div key={index} className="border-b border-gray-200 last:border-0 pb-3">
                    <button
                      onClick={() => toggleFaq(index)}
                      className="w-full text-left font-inter text-sm font-semibold text-gray-700 hover:text-[#2c7a7b] transition-colors flex justify-between items-center gap-2"
                    >
                      <span>{faq.question}</span>
                      <span className="text-[#2c7a7b] text-lg flex-shrink-0">
                        {openFaq === index ? '−' : '+'}
                      </span>
                    </button>
                    {openFaq === index && (
                      <p className="font-inter text-sm text-gray-600 mt-2 leading-relaxed">
                        {faq.answer}
                      </p>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Full FAQ Section */}
        <div className="mt-12 md:mt-16 bg-gradient-to-br from-gray-50 to-white rounded-2xl shadow-xl p-6 md:p-8 lg:p-12 border border-gray-100">
          <h2 className="font-poppins text-2xl md:text-3xl lg:text-4xl font-bold text-center text-[#2c7a7b] mb-3 md:mb-4">
            Frequently Asked Questions
          </h2>
          <p className="font-inter text-sm md:text-base text-center text-gray-600 mb-8 md:mb-12 max-w-2xl mx-auto">
            Everything you need to know about MediVision. Can't find what you're looking for? Feel free to contact us above.
          </p>
          
          <div className="max-w-4xl mx-auto space-y-4">
            {faqs.map((faq, index) => (
              <div 
                key={index} 
                className="bg-white rounded-lg shadow-md overflow-hidden transition-all duration-300 hover:shadow-lg"
              >
                <button
                  onClick={() => toggleFaq(index)}
                  className="w-full text-left p-6 font-poppins font-semibold text-gray-800 hover:text-[#2c7a7b] transition-colors flex justify-between items-center gap-4"
                >
                  <span className="text-lg">{faq.question}</span>
                  <span className={`text-2xl text-[#2c7a7b] flex-shrink-0 transition-transform duration-300 ${openFaq === index ? 'rotate-180' : ''}`}>
                    ⌄
                  </span>
                </button>
                {openFaq === index && (
                  <div className="px-6 pb-6 pt-2 font-inter text-gray-600 leading-relaxed animate-fadeIn">
                    {faq.answer}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>

        {/* Social Media Section */}
        <div className="mt-12 md:mt-16 text-center">
          <h3 className="font-poppins text-xl md:text-2xl font-bold text-gray-800 mb-4 md:mb-6">Connect With Us</h3>
          <div className="flex justify-center gap-4 md:gap-6">
            <a href="#" className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] text-white w-12 h-12 md:w-14 md:h-14 rounded-full flex items-center justify-center hover:shadow-lg transition-all transform hover:scale-110">
              <span className="text-lg md:text-xl">f</span>
            </a>
            <a href="#" className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] text-white w-12 h-12 md:w-14 md:h-14 rounded-full flex items-center justify-center hover:shadow-lg transition-all transform hover:scale-110">
              <span className="text-lg md:text-xl">𝕏</span>
            </a>
            <a href="#" className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] text-white w-12 h-12 md:w-14 md:h-14 rounded-full flex items-center justify-center hover:shadow-lg transition-all transform hover:scale-110">
              <span className="text-lg md:text-xl">in</span>
            </a>
            <a href="#" className="bg-gradient-to-br from-[#234e52] to-[#2c7a7b] text-white w-12 h-12 md:w-14 md:h-14 rounded-full flex items-center justify-center hover:shadow-lg transition-all transform hover:scale-110">
              <span className="text-lg md:text-xl">✉</span>
            </a>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Contact;
