import React from 'react';
import { images } from '../assets/images';

function DiagnosisCards({ activePage, setActivePage }) {
  const cards = [
    {
      id: 'skin',
      title: 'Derma',
      color: 'from-[#80b3c4] to-[#6ba3b3]',
      image: images["derma.png"],
      isActive: activePage === 'skin',
    },
    {
      id: 'teeth',
      title: 'Dental',
      color: 'from-[#3f86c8] to-[#2d6ba8]',
      image: images["dental.png"],
      isActive: activePage === 'teeth',
    },
    {
      id: 'hair',
      title: 'Tricho',
      color: 'from-[#137c7e] to-[#0d5f61]',
      image: images["tricho.png"],
      isActive: activePage === 'hair',
    },
  ];

  const handleCardClick = (cardId) => {
    setActivePage(cardId);
  };

  return (
    <div className="absolute right-0 left-0 mx-auto md:right-[3vw] md:left-auto lg:right-[5vw] top-[70%] md:top-1/2 -translate-y-1/2 flex flex-row md:flex-col gap-2 md:gap-6 z-[15] px-2 md:px-0 w-full md:w-auto justify-center md:justify-center">
      {cards.map((card, index) => (
        <button
          key={card.id}
          onClick={() => handleCardClick(card.id)}
          style={{ transitionDelay: `${index * 50}ms` }}
          className={`group relative w-[110px] h-[65px] md:w-[17vw] md:h-[15vh] flex-shrink-0 rounded-[14px] md:rounded-[24px] overflow-hidden transition-all duration-400 ease-out ${
            card.isActive 
              ? 'scale-105 shadow-2xl ring-2 md:ring-4 ring-white/60' 
              : 'hover:scale-102 hover:shadow-xl shadow-lg'
          }`}
        >
          {/* Background Gradient */}
          <div className={`absolute inset-0 bg-gradient-to-br ${card.color} transition-all duration-400 ease-out`} />
          
          {/* White Section */}
          <div className="absolute right-0 top-0 bottom-0 w-[55px] md:w-[10vw] bg-white rounded-l-[14px] md:rounded-l-[24px] transition-all duration-300 ease-out" />
          
          {/* Icon Circle - Larger size */}
          <div className="absolute left-[2px] md:left-[0.6vw] top-1/2 -translate-y-1/2 w-[42px] h-[42px] md:w-[6vw] md:h-[12vh] bg-white/30 backdrop-blur-sm rounded-xl md:rounded-2xl flex items-center justify-center shadow-lg transition-all duration-300 ease-out group-hover:scale-105 overflow-visible">
            <img 
              src={card.image} 
              alt={card.title} 
              className={`object-contain transition-transform duration-300 ease-out group-hover:scale-110 ${
                card.id === 'skin' ? 'w-[84px] h-[84px] md:w-[16vw] md:h-[32vh]' : 'w-[126px] h-[126px] md:w-[24vw] md:h-[48vh]'
              }`}
            />
          </div>

          {/* Title */}
          <div className="absolute right-0 top-1/2 -translate-y-1/2 w-[55px] md:w-[10vw] flex items-center justify-center transition-all duration-300 ease-out">
            <p className="font-poppins font-semibold text-[10px] md:text-[1.8vw] text-gray-800 leading-tight">
              {card.title}
            </p>
          </div>

          {/* Active Indicator */}
          {card.isActive && (
            <div className="absolute left-0 top-1/2 -translate-y-1/2 w-1 h-[22px] md:h-[6.3vh] bg-white rounded-r-full transition-all duration-300 ease-out animate-slideIn" />
          )}
        </button>
      ))}
    </div>
  );
}

export default DiagnosisCards;
