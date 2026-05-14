import { Button } from "@/components/ui/button";
import { Shield, Zap, Server, ChevronRight, CheckCircle2, FileText, Scan } from "lucide-react";
import { motion } from "framer-motion";

export default function ForEnterprises() {
  const highlights = [
    {
      icon: <Shield className="w-5 h-5" />,
      label: "Secure Air-gapped Deployment",
      desc: "Full on-prem support for highly sensitive scientific and government data."
    },
    {
      icon: <Zap className="w-5 h-5" />,
      label: "Hyperscale Infrastructure",
      desc: "Process millions of pages of unstructured data per hour with zero lag."
    },
    {
      icon: <Server className="w-5 h-5" />,
      label: "Dedicated Enterprise Support",
      desc: "24/7 priority assistance and custom engineering SLAs for your team."
    },
  ];

  return (
    <section className="py-24 bg-white overflow-hidden border-t border-slate-50">
      <div className="max-w-7xl mx-auto px-6">
        <div className="flex flex-col lg:flex-row gap-20 items-center">

          {/* Visual Side - Security Data Flow */}
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.8 }}
            className="flex-1 relative order-2 lg:order-1 pt-4 md:pt-0"
          >
            <div className="relative w-full max-w-2xl mx-auto h-[350px] sm:h-[400px] flex items-center justify-between px-2 sm:px-10 scale-[0.7] sm:scale-100 origin-center sm:origin-left">
              {/* Connecting Lines (SVG) with Live Flow */}
              <svg className="absolute inset-0 w-full h-full pointer-events-none" preserveAspectRatio="none">
                <defs>
                  <linearGradient id="flowGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stopColor="transparent" />
                    <stop offset="50%" stopColor="#2E5A88" stopOpacity="0.5" />
                    <stop offset="100%" stopColor="transparent" />
                  </linearGradient>
                </defs>

                {/* Vertical Paths with Dash Animation */}
                {[
                  "M 80,100 C 180,100 180,200 240,200",
                  "M 80,200 L 240,200",
                  "M 80,300 C 180,300 180,200 240,200",
                  "M 330,200 L 380,200",
                  "M 440,200 C 480,200 500,100 540,100",
                  "M 440,200 L 540,200",
                  "M 440,200 C 480,200 500,300 540,300"
                ].map((path, idx) => (
                  <g key={idx}>
                    <path d={path} fill="none" stroke="#f1f5f9" strokeWidth="2" />
                    <motion.path
                      d={path}
                      fill="none"
                      stroke="#2E5A88"
                      strokeWidth="2"
                      strokeDasharray="10 20"
                      animate={{ strokeDashoffset: [-60, 0] }}
                      transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                      className="opacity-20"
                    />
                  </g>
                ))}

                {/* Pulse Particles */}
                <motion.circle r="4" fill="#2E5A88" initial={{ cx: 80, cy: 200, opacity: 0 }}>
                  <animate attributeName="cx" from="80" to="240" dur="2s" repeatCount="indefinite" />
                  <animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite" />
                </motion.circle>
                <motion.circle r="4" fill="#2E5A88" initial={{ cx: 440, cy: 200, opacity: 0 }}>
                  <animate attributeName="cx" from="440" to="540" dur="1.5s" repeatCount="indefinite" />
                  <animate attributeName="opacity" values="0;1;0" dur="1.5s" repeatCount="indefinite" />
                </motion.circle>
              </svg>

              {/* Input Column */}
              <div className="flex flex-col gap-16 relative z-10">
                <motion.div whileHover={{ scale: 1.1 }} className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-white shadow-lg border border-slate-50 flex items-center justify-center font-black text-xs">PDF</motion.div>
                <motion.div whileHover={{ scale: 1.1 }} className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-white shadow-lg border border-slate-50 flex items-center justify-center font-black text-xs">
                  <FileText className="w-6 h-6 text-slate-900" />
                </motion.div>
                <motion.div whileHover={{ scale: 1.1 }} className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-white shadow-lg border border-slate-50 flex items-center justify-center font-black text-xs">
                  <Scan className="w-6 h-6 text-slate-900" />
                </motion.div>
              </div>

              {/* Central Processing Node */}
              <div className="relative flex items-center gap-6 sm:gap-16 z-10">
                <motion.div 
                  animate={{ scale: [1, 1.05, 1], rotate: [0, 1, -1, 0] }}
                  transition={{ duration: 4, repeat: Infinity }}
                  className="w-24 h-24 sm:w-32 sm:h-32 rounded-[2rem] sm:rounded-[2.5rem] bg-white flex items-center justify-center p-2 shadow-2xl shadow-byc-teal/20 border border-slate-100 overflow-hidden"
                >
                   <img src="/logo.png" alt="Scriptant" className="w-full h-full object-contain mix-blend-multiply" />
                </motion.div>
                
                {/* Security Gate */}
                <motion.div 
                  animate={{ y: [0, -5, 0] }}
                  transition={{ duration: 3, repeat: Infinity }}
                  className="w-10 h-10 sm:w-14 sm:h-14 rounded-full bg-white shadow-xl border border-slate-50 flex items-center justify-center text-byc-teal"
                >
                   <Shield className="w-5 h-5 sm:w-6 sm:h-6" />
                </motion.div>
              </div>

              {/* Output Column */}
              <div className="flex flex-col gap-16 relative z-10">
                <div className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-white shadow-lg border border-slate-50 flex items-center justify-center font-black text-xs text-byc-teal transition-transform hover:scale-110">Md</div>
                <div className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-white shadow-lg border border-slate-50 flex items-center justify-center font-black text-xs text-byc-teal transition-transform hover:scale-110">Tex</div>
                <div className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-white shadow-lg border border-slate-100 flex items-center justify-center font-black text-xs text-byc-teal transition-transform hover:scale-110">W</div>
              </div>
            </div>
          </motion.div>

          {/* Text Content */}
          <div className="flex-1 space-y-8 sm:space-y-10 order-1 lg:order-2">
            <div className="space-y-4 sm:space-y-6 text-center lg:text-left">
              <motion.p
                initial={{ opacity: 0, y: 10 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                className="text-byc-teal font-black uppercase tracking-[0.3em] text-xs"
              >
                Enterprise Solutions
              </motion.p>
              <h2 className="text-3xl sm:text-4xl md:text-5xl font-black text-slate-900 leading-tight">
                Secure <span className="text-byc-teal">Enterprise</span> <br className="hidden sm:block" /> Conversion.
              </h2>
              <motion.p
                initial={{ opacity: 0, y: 10 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: 0.2 }}
                className="text-slate-500 text-lg md:text-xl font-medium leading-relaxed max-w-xl mx-auto lg:mx-0"
              >
                Accurately convert billions of pages into machine-readable data with grade-A security standards and dedicated infrastructure.
              </motion.p>
            </div>

            <div className="space-y-6">
              {highlights.map((h, i) => (
                <motion.div
                  key={i}
                  initial={{ opacity: 0, x: 20 }}
                  whileInView={{ opacity: 1, x: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.1 }}
                  className="flex gap-5 p-4 rounded-2xl hover:bg-slate-50 transition-colors"
                >
                  <div className="w-12 h-12 rounded-xl bg-byc-teal/10 flex items-center justify-center text-byc-teal flex-shrink-0">
                    {h.icon}
                  </div>
                  <div>
                    <h3 className="font-bold text-slate-900">{h.label}</h3>
                    <p className="text-sm text-slate-500 leading-relaxed">{h.desc}</p>
                  </div>
                </motion.div>
              ))}
            </div>

            <div className="flex flex-wrap items-center justify-center lg:justify-start gap-6 pt-4">
              <Button size="lg" className="bg-byc-teal hover:bg-byc-teal/90 text-white font-bold rounded-full px-10 py-6 h-auto text-lg shadow-xl shadow-byc-teal/20">
                Request Quote
              </Button>
              <Button size="lg" variant="ghost" className="text-slate-900 font-bold hover:text-byc-teal flex items-center gap-2">
                Learn Safety Protocol <ChevronRight className="w-5 h-5" />
              </Button>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
