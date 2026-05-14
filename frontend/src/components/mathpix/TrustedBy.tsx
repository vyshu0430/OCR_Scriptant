import { motion } from "framer-motion";

const logos = [
  { name: "Anthropic", src: "https://upload.wikimedia.org/wikipedia/commons/7/78/Anthropic_logo.svg" },
  { name: "OpenAI", src: "https://upload.wikimedia.org/wikipedia/commons/9/97/OpenAI_logo_2025.svg" },
  { name: "Google Gemini", src: "https://upload.wikimedia.org/wikipedia/commons/8/8a/Google_Gemini_logo.svg" },
  { name: "Stanford", src: "https://upload.wikimedia.org/wikipedia/commons/a/a9/Stanford_wordmark_%282012%29.svg" },
  { name: "Tencent", src: "https://upload.wikimedia.org/wikipedia/commons/6/6a/Tencent_logo_2017.svg" },
  { name: "Chegg", src: "https://upload.wikimedia.org/wikipedia/commons/8/8a/Chegg_logo.svg" },
  { name: "Coursera", src: "https://www.vectorlogo.zone/logos/coursera/coursera-ar21.svg" },
  { name: "Mathpix", src: "https://mathpix.com/images/mathpix-logo.svg" },
];

export default function TrustedBy() {
  return (
    <section className="py-12 bg-white border-y border-slate-100 overflow-hidden">
      <div className="max-w-7xl mx-auto px-6 mb-8">
        <motion.p
          initial={{ opacity: 0, y: 10 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center text-xs font-bold text-slate-400 uppercase tracking-[0.3em]"
        >
          Industry Leaders Trust Scriptant
        </motion.p>
      </div>

      <div className="relative flex items-center overflow-x-hidden">
        <div className="flex animate-marquee whitespace-nowrap py-2">
          {[...logos, ...logos].map((logo, idx) => (
            <div
              key={`${logo.name}-${idx}`}
              className="flex items-center mx-12 opacity-50 hover:opacity-100 transition-all duration-500 cursor-default"
            >
              <img 
                src={logo.src} 
                alt={`${logo.name} logo`} 
                className="h-8 w-auto object-contain max-w-[140px]"
              />
            </div>
          ))}
        </div>

        <div className="absolute top-0 flex animate-marquee2 whitespace-nowrap py-2">
          {[...logos, ...logos].map((logo, idx) => (
            <div
              key={`${logo.name}-2-${idx}`}
              className="flex items-center mx-12 opacity-50 hover:opacity-100 transition-all duration-500 cursor-default"
            >
              <img 
                src={logo.src} 
                alt={`${logo.name} logo`} 
                className="h-8 w-auto object-contain max-w-[140px]"
              />
            </div>
          ))}
        </div>
        
        {/* Gradients for smooth fading edges */}
        <div className="absolute inset-y-0 left-0 w-40 bg-gradient-to-r from-white to-transparent z-10" />
        <div className="absolute inset-y-0 right-0 w-40 bg-gradient-to-l from-white to-transparent z-10" />
      </div>
    </section>
  );
}
