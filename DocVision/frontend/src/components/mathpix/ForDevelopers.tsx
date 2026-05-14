import { motion } from "framer-motion";
import { Code2, ChevronRight, Binary, FlaskConical, PenTool, GraduationCap } from "lucide-react";
import { Button } from "@/components/ui/button";

const codeSnippet = `{
  "status": "success",
  "data": {
    "text": "E = mc^2",
    "latex": "E = mc^{2}",
    "confidence": 0.998
  }
}`;

export default function ForDevelopers() {
  const features = [
    {
      icon: <GraduationCap className="w-6 h-6" />,
      title: "Academic OCR",
      desc: "Transform complex equations and scientific notation into clean LaTeX and MathML.",
      bg: "bg-slate-50"
    },
    {
      icon: <FlaskConical className="w-6 h-6" />,
      title: "Chemical Notation",
      desc: "Deep support for SMILES, chemical structures, and molecular formulas.",
      bg: "bg-slate-50"
    },
    {
      icon: <PenTool className="w-6 h-6" />,
      title: "Handwriting Analysis",
      desc: "Industry-leading recognition for cursive and printed scientific handwriting.",
      bg: "bg-slate-50"
    },
    {
      icon: <Binary className="w-6 h-6" />,
      title: "Structured Data",
      desc: "Automated extraction of tables and nested data directly from documents.",
      bg: "bg-slate-50"
    },
  ];

  return (
    <section className="py-24 bg-byc-lavender overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-20 space-y-4">
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-byc-teal font-black uppercase tracking-[0.2em] text-xs"
          >
            Engineering Excellence
          </motion.p>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="text-4xl md:text-5xl font-black text-slate-900"
          >
            Built for <span className="text-byc-teal">Developers</span>
          </motion.h2>
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="w-20 h-1.5 bg-byc-teal mx-auto rounded-full"
          />
        </div>

        <div className="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Feature Grid - BYC Service Style */}
          <div className="grid sm:grid-cols-2 gap-4 sm:gap-6">
            {features.map((f, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
                className="group p-6 sm:p-8 rounded-[1.5rem] sm:rounded-[2rem] bg-white border border-slate-100 shadow-sm hover:shadow-xl hover:-translate-y-2 transition-all duration-500"
              >
                <div className={`w-12 h-12 sm:w-14 sm:h-14 rounded-xl sm:rounded-2xl ${f.bg} flex items-center justify-center text-slate-900 mb-4 sm:mb-6 group-hover:scale-110 transition-transform`}>
                  {f.icon}
                </div>
                <h3 className="text-lg sm:text-xl font-black text-slate-900 mb-2 sm:mb-3">{f.title}</h3>
                <p className="text-slate-500 text-xs sm:text-sm leading-relaxed">{f.desc}</p>
              </motion.div>
            ))}
          </div>

          {/* Code Showcase Side */}
          <div className="relative mt-12 lg:mt-0">
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.8 }}
              className="bg-white p-6 sm:p-10 rounded-[2rem] sm:rounded-[2.5rem] shadow-2xl border border-slate-100 relative overflow-hidden"
            >
              <div className="space-y-6">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-full bg-byc-teal/10 flex items-center justify-center text-byc-teal">
                    <Code2 className="w-5 h-5" />
                  </div>
                  <h3 className="text-xl sm:text-2xl font-black text-slate-900">Simple API Integration</h3>
                </div>

                <p className="text-slate-500 text-sm sm:text-base leading-relaxed">
                  Our REST API is built for scale and simplicity. Get up and running in minutes with comprehensive SDKs and clear documentation.
                </p>

                <div className="bg-slate-900 rounded-2xl sm:rounded-3xl p-4 sm:p-6 overflow-hidden">
                  <div className="flex gap-1.5 mb-4">
                    <div className="w-2 h-2 rounded-full bg-red-400" />
                    <div className="w-2 h-2 rounded-full bg-yellow-400" />
                    <div className="w-2 h-2 rounded-full bg-green-400" />
                  </div>
                  <pre className="text-xs sm:text-sm font-mono text-white/90 leading-normal overflow-x-auto">
                    <code>{codeSnippet}</code>
                  </pre>
                </div>

                <div className="flex flex-col sm:flex-row gap-4">
                  <Button className="bg-byc-teal hover:bg-byc-teal/90 text-white font-bold rounded-full px-8 py-4 sm:py-6 h-auto text-base sm:text-lg shadow-lg shadow-byc-teal/20 w-full sm:w-auto">
                    Get API Key
                  </Button>
                  <Button variant="outline" className="border-slate-200 text-slate-900 font-bold rounded-full px-8 py-4 sm:py-6 h-auto text-base sm:text-lg hover:bg-slate-50 w-full sm:w-auto">
                    Documentation <ChevronRight className="w-5 h-5 ml-2" />
                  </Button>
                </div>
              </div>

              {/* Decorative accent */}
              <div className="absolute top-0 right-0 w-32 h-32 bg-byc-teal/5 rounded-full blur-3xl -mr-16 -mt-16" />
            </motion.div>

            {/* Floating badge */}
            <motion.div
              animate={{ y: [0, -10, 0] }}
              transition={{ duration: 4, repeat: Infinity, ease: "easeInOut" }}
              className="absolute -bottom-4 sm:-bottom-6 -left-4 sm:-left-6 bg-white p-3 sm:p-5 rounded-xl sm:rounded-2xl shadow-xl border border-slate-100 flex items-center gap-3 sm:gap-4 z-20 scale-75 sm:scale-100 origin-bottom-left"
            >
              <div className="w-8 h-8 sm:w-10 sm:h-10 rounded-full bg-byc-teal flex items-center justify-center text-white">
                <Binary className="w-4 h-4 sm:w-5 h-5" />
              </div>
              <div>
                <div className="text-[8px] sm:text-[10px] font-black uppercase text-slate-400 tracking-widest">System Latency</div>
                <div className="text-base sm:text-lg font-black text-slate-900">120ms</div>
              </div>
            </motion.div>
          </div>
        </div>
      </div>
    </section>
  );
}
