import React from 'react';
import { images } from '../assets/images';

function Logo({ onNavigate }) {
  return (
    <button 
      onClick={() => onNavigate && onNavigate('diagnosis')}
      className="flex items-center gap-0 h-12 md:h-16 lg:h-20 w-auto cursor-pointer hover:opacity-90 transition-opacity"
    >
      <div className="relative w-12 h-full md:w-16 lg:w-20">
        <img 
          src={images.picsart2511072309476531} 
          alt="MediVision Logo" 
          className="absolute inset-0 w-full h-full object-contain object-center"
          loading="eager"
          fetchpriority="high"
          width="80"
          height="80"
        />
      </div>
      <div className="flex items-center justify-center px-1.5 md:px-2 lg:px-2.5">
        <p className="text-[18px] md:text-[24px] lg:text-[29px] text-center text-white leading-normal whitespace-nowrap">
          <span className="font-poppins font-extrabold">MEDI</span>
          <span className="font-lora italic">VISION</span>
        </p>
      </div>
    </button>
  );
}

export default Logo;
