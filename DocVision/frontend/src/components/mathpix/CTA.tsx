import { Button } from "@/components/ui/button";
import { motion } from "framer-motion";
import { MoveRight, Sparkles } from "lucide-react";

export default function CTA() {
  return (
    <section className="py-32 bg-[#050914] relative overflow-hidden">
      {/* Subtle Ambient Glow */}
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-blue-900/10 via-transparent to-transparent opacity-50" />

      <div className="max-w-5xl mx-auto px-6 text-center relative z-10 space-y-14">
        <div className="space-y-8">
            <motion.div
               initial={{ opacity: 0, scale: 0.9 }}
               whileInView={{ opacity: 1, scale: 1 }}
               viewport={{ once: true }}
               className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full border border-white/10 bg-white/5 text-[10px] font-black uppercase tracking-[0.2em] text-white/60"
            >
               <Sparkles className="w-3 h-3 text-blue-400" /> Ready to Scale?
            </motion.div>
            
            <motion.h2
               initial={{ opacity: 0, y: 30 }}
               whileInView={{ opacity: 1, y: 0 }}
               viewport={{ once: true }}
               transition={{ duration: 0.8 }}
               className="text-4xl sm:text-6xl md:text-8xl font-black text-white leading-[1] sm:leading-[0.9] tracking-tight"
            >
               Transform Your <br />
               <span className="text-blue-400/80">Science</span> Into Data.
            </motion.h2>

            <motion.p
               initial={{ opacity: 0, y: 20 }}
               whileInView={{ opacity: 1, y: 0 }}
               viewport={{ once: true }}
               transition={{ duration: 0.8, delay: 0.1 }}
               className="text-base sm:text-lg md:text-xl text-slate-400 font-medium max-w-2xl mx-auto leading-relaxed px-4"
            >
               Join 3M+ researchers and developers worldwide building the next generation of scientific breakthroughs.
            </motion.p>
        </div>

        <motion.div
           initial={{ opacity: 0, y: 20 }}
           whileInView={{ opacity: 1, y: 0 }}
           viewport={{ once: true }}
           transition={{ duration: 0.8, delay: 0.2 }}
           className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <a href="/login?mode=signup" className="w-full sm:w-auto">
            <Button
              size="lg"
              className="bg-[#2E5A88] hover:bg-[#254c75] text-white font-black rounded-full px-8 sm:px-10 py-5 sm:py-7 h-auto text-base sm:text-lg shadow-xl shadow-blue-900/20 group w-full sm:w-auto"
            >
              Get Started for Free <MoveRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
            </Button>
          </a>
          <Button
            size="lg"
            variant="outline"
            className="bg-white hover:bg-white/90 border-transparent text-slate-900 font-black rounded-full px-8 sm:px-10 py-5 sm:py-7 h-auto text-base sm:text-lg w-full sm:w-auto"
          >
            Contact Sales
          </Button>
        </motion.div>
        
        <motion.div
           initial={{ opacity: 0 }}
           whileInView={{ opacity: 1 }}
           viewport={{ once: true }}
           transition={{ delay: 0.5 }}
           className="flex items-center justify-center gap-4 pt-4"
        >
           <span className="text-[10px] font-bold text-slate-600 uppercase tracking-[0.2em]">No Credit Card Required</span>
           <div className="w-1 h-1 rounded-full bg-slate-800" />
           <span className="text-[10px] font-bold text-slate-600 uppercase tracking-[0.2em]">Enterprise Ready</span>
           <div className="w-1 h-1 rounded-full bg-slate-800" />
           <span className="text-[10px] font-bold text-slate-600 uppercase tracking-[0.2em]">AWS Infrastructure</span>
        </motion.div>
      </div>
    </section>
  );
}
