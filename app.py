import React from 'react';
import Button from './Button';
import styles from '../styles/Hero.module.css';

const Hero: React.FC = () => {
  return (
    <section className="relative flex items-center justify-center min-h-[85vh] pt-20 pb-16 overflow-hidden">
      
      {/* Animated Background Layer */}
      <div className="absolute inset-0 animated-bg opacity-50 z-0"></div>
      
      <div className="relative z-10 max-w-7xl w-full px-4 sm:px-6 lg:px-8 text-center">
        
        {/* Headline */}
        <h1 className="text-6xl sm:text-7xl lg:text-8xl font-extrabold text-white mb-6 leading-tight tracking-tight">
          <span className="gradient-text">Try Clothes Virtually</span> <br />
          with AI Fashion Tech
        </h1>
        
        {/* Subtext */}
        <p className="max-w-3xl mx-auto text-xl text-gray-300 mb-10 pt-4">
          Experience the future of fashion. See exactly how items look on you, instantly and realistically, powered by cutting-edge AI simulation.
        </p>

        {/* CTAs */}
        <div className="flex justify-center gap-4">
          <Button onClick={() => console.log('Try Now Clicked')} className="text-lg">
            Try Now (Free)
          </Button>
          <Button onClick={() => console.log('Explore Clicked')} variant="secondary" className="text-lg">
            Explore Features
          </Button>
        </div>
      </div>
    </section>
  );
};

export default Hero;
