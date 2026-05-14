import { motion } from "framer-motion";

const featureTags = [
  "PDF Conversion",
  "Convert API",
  "Image Conversion",
  "Chrome Extension",
  "PDF Search",
  "PDF Reader",
  "Collaboration",
  "Handwriting Recognition",
  "Digital Ink",
  "Chemistry OCR",
  "Table OCR",
  "Scriptant Markdown",
  "All Supported Languages",
  "Secure Conversion",
  "On-Prem PDF Cloud",
  "PDF Data Extraction",
  "Markdown Conversion",
  "Scriptant CLI",
];

export default function ExploreFeatures() {
  return (
    <section className="py-24 bg-byc-lavender overflow-hidden">
      <div className="max-w-7xl mx-auto px-6 text-center space-y-12">
        <div className="space-y-6">
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-byc-teal font-black uppercase tracking-[0.3em] text-xs"
          >
            Capabilities
          </motion.p>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="text-3xl md:text-5xl font-black text-slate-900 leading-tight"
          >
            Explore More <span className="text-byc-teal">Features</span>
          </motion.h2>
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="w-16 h-1.5 bg-byc-teal mx-auto rounded-full"
          />
        </div>

        <motion.div
          initial={{ opacity: 0 }}
          whileInView={{ opacity: 1 }}
          viewport={{ once: true }}
          className="flex flex-wrap justify-center gap-4 max-w-4xl mx-auto"
        >
          {featureTags.map((tag, i) => (
            <motion.a
              key={tag}
              initial={{ opacity: 0, scale: 0.9 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.03 }}
              href="#"
              className="px-6 py-3 rounded-full bg-white border border-slate-100 text-sm font-bold text-slate-500 hover:text-byc-teal hover:border-byc-teal hover:shadow-xl hover:-translate-y-1 transition-all duration-300"
            >
              {tag}
            </motion.a>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
