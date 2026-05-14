import { Button } from "@/components/ui/button";
import { Apple, Monitor, Globe, ChevronRight, Binary, Layout, MousePointer2, PenTool, Database, Cpu, Users, RefreshCw, Share2, CheckCircle2, Settings, Scan, ClipboardCheck } from "lucide-react";
import { motion } from "framer-motion";

export default function SnipProducts() {
  return (
    <section className="py-24 bg-[#020617] overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-24 space-y-6">
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-white/40 font-black uppercase tracking-[0.4em] text-xs"
          >
            Authoring Ecosystem
          </motion.p>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="text-5xl md:text-7xl font-black text-white leading-tight tracking-tight"
          >
            Powering <span className="text-[#2E5A88]">Scientific</span> Discovery
          </motion.h2>
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="w-24 h-1.5 bg-[#2E5A88] mx-auto rounded-full"
          />
        </div>

        {/* Unified Scientific Suite Hub */}
        <motion.div
          initial={{ opacity: 0, y: 40 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 1 }}
          className="relative bg-[#050914] rounded-[3rem] sm:rounded-[4rem] border border-white/5 shadow-[0_50px_100px_-15px_rgba(0,0,0,0.5)] overflow-hidden"
        >
          {/* Internal Glows */}
          <div className="absolute top-0 left-1/4 w-[500px] h-[500px] bg-blue-900/10 rounded-full blur-[120px] -mt-64 -ml-64 pointer-events-none" />
          <div className="absolute bottom-0 right-1/4 w-[500px] h-[500px] bg-[#2E5A88]/10 rounded-full blur-[120px] -mb-64 -mr-64 pointer-events-none" />

          {/* Suite Grid Navigation / Panels */}
          <div className="grid lg:grid-cols-2 gap-px bg-white/5">
            
            {/* PANEL 1: SNIP WEB */}
            <div className="relative p-8 sm:p-12 lg:p-20 bg-[#050914] flex flex-col justify-between group">
              <div className="space-y-12 relative z-10">
                <div className="flex items-center gap-4">
                  <div className="w-14 h-14 rounded-2xl bg-[#2E5A88]/10 flex items-center justify-center text-[#2E5A88] border border-[#2E5A88]/20">
                    <Layout className="w-7 h-7" />
                  </div>
                  <div>
                    <h3 className="text-2xl sm:text-3xl font-black text-white">Scriptant <span className="text-[#2E5A88]">Snip Web</span></h3>
                    <div className="flex items-center gap-2 text-[10px] uppercase font-bold text-white/40 tracking-widest mt-1">
                      <Globe className="w-3 h-3" /> Cloud-Native Research
                    </div>
                  </div>
                </div>

                <p className="text-slate-400 text-base sm:text-lg leading-relaxed max-w-sm">
                  A high-performance markdown editor for mathematical and scientific research. Sync, share, and publish scientific papers in a clean, distraction-free environment.
                </p>

                <div className="flex flex-col sm:flex-row gap-4 pt-4">
                  <a href="/app">
                    <Button size="lg" className="bg-[#2E5A88] hover:bg-[#254c75] text-white font-black rounded-full px-10 py-7 h-auto text-lg shadow-xl shadow-blue-900/20 w-full sm:w-auto">
                      Launch Editor
                    </Button>
                  </a>
                  <Button size="lg" variant="ghost" className="text-white hover:text-[#2E5A88] hover:bg-white/5 font-bold w-full sm:w-auto">
                    See Features <ChevronRight className="w-5 h-5 ml-2" />
                  </Button>
                </div>
              </div>

              {/* Simulation Overlay for Snip Web */}
              <div className="mt-12 lg:mt-0 relative aspect-video bg-white/[0.02] rounded-3xl border border-white/10 p-4 backdrop-blur-sm group-hover:bg-white/[0.04] transition-colors duration-500 overflow-hidden shadow-2xl">
                 {/* Internal Logic Simulation */}
                 <div className="absolute top-4 right-4 flex flex-col gap-3 z-20">
                    {/* Neural Module */}
                    <motion.div 
                      animate={{ scale: [1, 1.02, 1] }}
                      transition={{ duration: 4, repeat: Infinity }}
                      className="bg-[#050914]/80 p-3 rounded-xl border border-white/5 shadow-2xl backdrop-blur-md"
                    >
                       <div className="flex items-center gap-2 mb-2">
                          <Cpu className="w-3 h-3 text-[#2E5A88] animate-pulse" />
                          <span className="text-[8px] font-black text-white uppercase tracking-tighter text-blue-400">Neural</span>
                       </div>
                       <div className="h-0.5 w-16 bg-white/10 rounded-full overflow-hidden">
                          <motion.div animate={{ width: ["10%", "90%", "30%", "90%"] }} transition={{ duration: 3, repeat: Infinity }} className="h-full bg-[#2E5A88]" />
                       </div>
                    </motion.div>
                    {/* Sync Module */}
                    <motion.div className="bg-[#050914]/80 p-3 rounded-xl border border-emerald-500/20 shadow-2xl backdrop-blur-md flex items-center gap-2">
                       <RefreshCw className="w-3 h-3 text-emerald-400 animate-spin-slow" />
                       <span className="text-[8px] font-black text-emerald-400 uppercase tracking-tighter">Sync Active</span>
                    </motion.div>
                 </div>

                 <div className="space-y-4 pt-2">
                    <div className="h-3 w-1/4 bg-white/10 rounded-full" />
                    <div className="p-4 bg-white/5 rounded-2xl border border-white/5 font-mono text-[10px] text-blue-400/80 min-h-[60px] relative">
                       {/* Floating Typing Simulation */}
                       <motion.div 
                         initial="hidden" 
                         whileInView="visible" 
                         variants={{ visible: { transition: { staggerChildren: 0.02 } }}}
                       >
                         {"\\int_{0}^{\\infty} e^{-x^2} dx = \\frac{\\sqrt{\\pi}}{2}".split("").map((c, i) => (
                           <motion.span key={i} variants={{ hidden: { opacity: 0 }, visible: { opacity: 1 }}}>{c}</motion.span>
                         ))}
                         <motion.div animate={{ opacity: [1, 0, 1] }} transition={{ repeat: Infinity, duration: 1 }} className="inline-block w-1 h-3 bg-blue-400 ml-1 translate-y-0.5" />
                       </motion.div>
                    </div>
                    <div className="space-y-2">
                       <div className="h-2 w-full bg-white/5 rounded-full" />
                       <div className="h-2 w-3/4 bg-white/5 rounded-full" />
                    </div>
                 </div>
              </div>
            </div>

            {/* PANEL 2: SNIPPING TOOL */}
            <div className="relative p-8 sm:p-12 lg:p-20 bg-[#050914] flex flex-col justify-between group">
              <div className="space-y-12 relative z-10">
                <div className="flex items-center gap-4">
                  <div className="w-14 h-14 rounded-2xl bg-white/5 flex items-center justify-center text-white border border-white/10">
                    <Scan className="w-7 h-7" />
                  </div>
                  <div>
                    <h3 className="text-2xl sm:text-3xl font-black text-white">Snipping Tool for <span className="text-[#2E5A88]">Desktop</span></h3>
                    <div className="flex items-center gap-2 text-[10px] uppercase font-bold text-white/40 tracking-widest mt-1">
                      <Monitor className="w-3 h-3" /> System Native OCR
                    </div>
                  </div>
                </div>

                <p className="text-slate-400 text-base sm:text-lg leading-relaxed max-w-sm">
                  The ultimate desktop utility for scientific figures. OCR any math, table, or chemical structure directly from your screen into your clipboard.
                </p>

                <div className="flex flex-wrap gap-3 pt-4">
                  {['macOS', 'Windows', 'Linux'].map((os) => (
                    <Button key={os} variant="outline" className="border-white/10 bg-white/5 text-white hover:bg-[#2E5A88] hover:border-[#2E5A88] rounded-xl px-6 py-4 h-auto text-sm font-bold transition-all">
                      {os === 'macOS' && <Apple className="w-4 h-4 mr-2" />}
                      {os === 'Windows' && <Monitor className="w-4 h-4 mr-2" />}
                      {os === 'Linux' && <Globe className="w-4 h-4 mr-2" />}
                      {os}
                    </Button>
                  ))}
                </div>
              </div>

              {/* Simulation Overlay for Snipping Tool */}
              <div className="mt-12 lg:mt-0 relative aspect-video bg-[#0A0F1D] rounded-3xl border border-white/10 overflow-hidden flex items-center justify-center group-hover:border-[#2E5A88]/30 transition-all duration-500 shadow-2xl group/over">
                 <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/carbon-fibre.png')] opacity-10" />
                 
                 {/* Desktop Context Background */}
                 <div className="text-white/5 font-serif text-[10px] p-6 text-center select-none space-y-2">
                    <div>{"\\Psi(x,t) = A e^{i(kx - \\omega t)}"}</div>
                    <div>{"H \\Psi = E \\Psi"}</div>
                    <div>{"\\int \\sin(x) dx"}</div>
                 </div>

                 {/* The Capture Frame */}
                 <motion.div 
                    animate={{ 
                      boxShadow: ["0 0 20px rgba(46,90,136,0.1)", "0 0 40px rgba(46,90,136,0.3)", "0 0 20px rgba(46,90,136,0.1)"]
                    }}
                    transition={{ duration: 3, repeat: Infinity }}
                    className="absolute inset-x-12 inset-y-10 border-2 border-[#2E5A88]/40 rounded-sm flex items-center justify-center bg-blue-400/5 group/over:scale-105 transition-transform duration-500"
                 >
                    <div className="absolute top-0 left-0 w-3 h-3 border-t-2 border-l-2 border-[#2E5A88]" />
                    <div className="absolute top-0 right-0 w-3 h-3 border-t-2 border-r-2 border-[#2E5A88]" />
                    <div className="absolute bottom-0 left-0 w-3 h-3 border-b-2 border-l-2 border-[#2E5A88]" />
                    <div className="absolute bottom-0 right-0 w-3 h-3 border-b-2 border-r-2 border-[#2E5A88]" />
                    
                    <motion.div 
                      animate={{ top: ["0%", "100%", "0%"] }} 
                      transition={{ duration: 4, repeat: Infinity, ease: "easeInOut" }}
                      className="absolute w-full h-0.5 bg-blue-400 shadow-[0_0_15px_blue] z-10" 
                    />

                    <div className="relative text-white font-serif text-base py-1.5 px-3 bg-[#2E5A88]/20 rounded backdrop-blur-sm border border-white/10">
                      {"\\int \\sin(x) dx"}
                    </div>
                 </motion.div>

                 {/* "Copied" Feedback */}
                 <motion.div 
                   initial={{ scale: 0, y: 10 }}
                   whileInView={{ scale: 1, y: 0 }}
                   transition={{ delay: 1, type: "spring" }}
                   className="absolute bottom-3 right-3 bg-white p-1.5 sm:p-2 rounded-lg shadow-2xl flex items-center gap-2 border border-slate-100 z-30"
                 >
                    <div className="w-5 h-5 bg-[#2E5A88] rounded-md flex items-center justify-center">
                       <ClipboardCheck className="w-3.5 h-3.5 text-white" />
                    </div>
                    <div>
                       <div className="text-[10px] font-black text-slate-900 leading-none uppercase">Copied</div>
                    </div>
                 </motion.div>
              </div>
            </div>
          </div>

          {/* Connected Footer Elements (ST Logo / Meta) */}
          <div className="p-8 sm:p-12 border-t border-white/5 flex flex-col md:flex-row items-center justify-between gap-8 bg-white/[0.01]">
             <div className="flex items-center gap-6">
                <div className="w-16 h-16 rounded-2xl bg-[#2E5A88] flex items-center justify-center font-black text-white text-2xl shadow-2xl shadow-[#2E5A88]/30">
                   ST
                </div>
                <div>
                   <div className="text-white font-black text-lg">Integrated Ecosystem</div>
                   <p className="text-white/40 text-sm">Synchronized across web, desktop, and logic modules.</p>
                </div>
             </div>
             
             <div className="flex gap-4">
                {[Binary, Settings, Database, Share2].map((Icon, i) => (
                   <div key={i} className="w-10 h-10 rounded-full border border-white/10 hover:border-[#2E5A88] hover:text-[#2E5A88] text-white/40 flex items-center justify-center transition-all cursor-pointer">
                      <Icon className="w-4 h-4" />
                   </div>
                ))}
             </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
