import { FileText, PenLine, Table2, Image, BookOpen, Zap, Globe, Search, ChevronRight } from "lucide-react";
import { motion } from "framer-motion";

const features = [
  {
    icon: PenLine,
    title: "Handwriting Recognition",
    desc: "Accurately detect and convert handwritten equations, text, and symbols from images or digital ink.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: FileText,
    title: "PDF Conversion",
    desc: "Transform complex PDFs with math, tables, and figures into editable, machine-readable formats.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: Table2,
    title: "Table OCR",
    desc: "Extract tables from images and PDFs with high accuracy, outputting structured CSV or LaTeX.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: Image,
    title: "Image Conversion",
    desc: "Convert any image containing math or text into LaTeX, Markdown, or plain text instantly.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: Globe,
    title: "Multi-Language",
    desc: "Recognize text in 60+ languages alongside mathematical notation and scientific symbols.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: Zap,
    title: "Real-time Speed",
    desc: "Lightning-fast OCR with sub-second response times for high-performance applications.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: BookOpen,
    title: "Scientific Markdown",
    desc: "A powerful superset of Markdown that handles chemistry and scientific notation natively.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
  {
    icon: Search,
    title: "Deep Search",
    desc: "Make scanned documents fully searchable with embedded text extraction and indexing.",
    bg: "bg-slate-50",
    color: "text-byc-teal"
  },
];

export default function Features() {
  return (
    <section className="py-32 bg-white overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-24 space-y-6">
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-byc-teal font-black uppercase tracking-[0.3em] text-xs"
          >
            Core Capabilities
          </motion.p>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="text-4xl md:text-6xl font-black text-slate-900 leading-tight"
          >
            Everything You Need <br />
            to <span className="text-byc-teal">Scale STEM</span>
          </motion.h2>
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="w-24 h-2 bg-byc-teal mx-auto rounded-full"
          />
        </div>

        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((f, i) => {
            const Icon = f.icon;
            return (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.05 }}
                whileHover={{ y: 12 }}
                className="group relative p-10 rounded-[2.5rem] bg-white border border-slate-100 shadow-sm hover:shadow-[0_20px_50px_rgba(30,58,138,0.15)] transition-all duration-500 cursor-default overflow-hidden"
              >
                {/* Light Navy Blue Cover Shadow - Slides Down on Hover */}
                <div className="absolute inset-0 bg-slate-900/[0.03] -translate-y-full group-hover:translate-y-0 transition-transform duration-700 ease-out z-0" />

                {/* Background decorative blob */}
                <div className="absolute -top-10 -right-10 w-32 h-32 bg-slate-50 rounded-full group-hover:bg-byc-teal/5 transition-colors duration-500" />
                
                <div className="relative z-10">
                  <div className={`w-16 h-16 rounded-[1.25rem] ${f.bg} flex items-center justify-center ${f.color} mb-8 shadow-sm group-hover:scale-110 group-hover:bg-white transition-all duration-500`}>
                    <Icon className="w-8 h-8" />
                  </div>
                  <h3 className="text-xl font-black text-slate-900 mb-4 group-hover:text-byc-teal transition-colors">
                    {f.title}
                  </h3>
                  <p className="text-slate-500 text-sm leading-relaxed mb-6 italic">
                    {f.desc}
                  </p>
                  <div className="flex items-center text-xs font-bold text-byc-teal opacity-0 group-hover:opacity-100 translate-x-[-10px] group-hover:translate-x-0 transition-all duration-500">
                    Learn More <ChevronRight className="w-4 h-4 ml-1" />
                  </div>
                </div>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
