import React from 'react';

function Footer() {
  const socialLinks = [
    { name: 'Facebook', url: '#', icon: 'F' },
    { name: 'Twitter', url: '#', icon: 'T' },
    { name: 'Instagram', url: '#', icon: 'I' },
  ];

  return (
    <div className="absolute bottom-[60px] left-[140px] z-30">
      <p className="font-poppins text-[18px] text-white/90 leading-normal mb-4">
        Follow Us
      </p>
      <div className="w-[60px] h-px bg-white/40 mb-5" />
      <div className="flex gap-3">
        {socialLinks.map((link, index) => (
          <a
            key={index}
            href={link.url}
            className="text-white hover:text-white transition-all"
            aria-label={link.name}
          >
            <div className="w-10 h-10 bg-white/15 backdrop-blur-sm rounded-full flex items-center justify-center hover:bg-white/25 hover:scale-110 transition-all">
              <span className="text-sm font-semibold">{link.icon}</span>
            </div>
          </a>
        ))}
      </div>
    </div>
  );
}

export default Footer;
