import { Button } from "@/components/ui/button";
import { motion } from "framer-motion";

export default function Hero() {
  return (
    <section className="relative min-h-screen w-full flex flex-col overflow-hidden bg-white">
      {/* Background Video */}
      <div className="absolute inset-0 z-0">
        <video
          autoPlay
          loop
          muted
          playsInline
          className="w-full h-full object-cover opacity-60"
        >
          <source src="https://assets.mixkit.co/videos/30565/30565-720.mp4" type="video/mp4" />
          Your browser does not support the video tag.
        </video>
        {/* White Gradient Overlay for premium feel and text readability */}
        <div className="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-white" />
      </div>

      {/* Main Content Area */}
      <div className="relative z-10 flex-1 flex items-center justify-center px-6 pt-48 md:pt-64 pb-12">
        <div className="max-w-5xl w-full text-center space-y-8 md:space-y-12">
          {/* Main Headline with Wipro-inspired lowercase typography */}
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 1, delay: 0.2, ease: "easeOut" }}
            className="space-y-4 md:space-y-6"
          >
            <h1 className="text-4xl sm:text-6xl md:text-8xl font-black text-primary leading-[1.1] tracking-tight lowercase">
              Intelligent <br className="hidden sm:block" />
              <span className="text-foreground">Document Extraction.</span>
            </h1>
            <p className="text-lg md:text-2xl text-muted-foreground font-medium max-w-2xl mx-auto leading-relaxed opacity-80 px-4">
              Consulting-led. Industry-focused. <br className="hidden md:block" /> Precision-engineered for scientific data.
            </p>
          </motion.div>

          {/* Action Buttons */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="flex flex-col items-center justify-center gap-4 sm:gap-6"
          >
            <div className="flex flex-col sm:flex-row gap-4 sm:gap-6 w-full sm:w-auto">
              <a href="/login?mode=login" className="w-full sm:w-auto">
                <Button
                  size="lg"
                  className="bg-primary hover:bg-primary/90 text-primary-foreground font-bold px-8 sm:px-12 py-6 sm:py-8 text-lg sm:text-xl rounded-full shadow-2xl shadow-primary/30 transition-all hover:scale-105 w-full"
                >
                  Launch Scriptant App
                </Button>
              </a>
              <Button
                size="lg"
                variant="ghost"
                className="text-primary font-bold px-8 sm:px-10 py-6 sm:py-8 text-lg sm:text-xl hover:bg-primary/5 rounded-full transition-all group w-full sm:w-auto"
              >
                View API Docs <span className="inline-block group-hover:translate-x-1 transition-transform ml-2">→</span>
              </Button>
            </div>
          </motion.div>
        </div>
      </div>

      {/* Modern Mouse Scroll Indicator */}
      <div className="relative z-10 py-8 flex flex-col items-center justify-center group pointer-events-none">
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.5, duration: 1 }}
          className="flex flex-col items-center gap-2"
        >
          <span className="text-[10px] uppercase tracking-[0.3em] font-bold text-primary/40">Scroll</span>
          <motion.div 
            animate={{ height: [24, 48, 24] }}
            transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
            className="w-0.5 bg-gradient-to-b from-primary/40 to-transparent rounded-full" 
          />
        </motion.div>
      </div>
    </section>
  );
}
