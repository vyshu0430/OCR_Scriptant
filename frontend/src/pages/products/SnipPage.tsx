import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import Navbar from "@/components/mathpix/Navbar";
import Footer from "@/components/mathpix/Footer";
import { Scissors, Zap, Image, Download, CheckCircle2, ArrowRight } from "lucide-react";

const features = [
  { icon: Scissors, title: "One-Click Capture", desc: "Instantly snip any math, table, or text from your screen with a single click or keyboard shortcut." },
  { icon: Zap, title: "Instant Conversion", desc: "Real-time conversion of snipped content into LaTeX, Markdown, or plain text in milliseconds." },
  { icon: Image, title: "Smart Region Detection", desc: "AI automatically detects and crops the optimal region — no manual selection needed." },
  { icon: Download, title: "Multi-Format Export", desc: "Export directly to your clipboard, or download as LaTeX, SVG, PNG, or MathML." },
];

const steps = [
  { num: "01", title: "Install Snip", desc: "Download and install Scriptant Snip for your platform." },
  { num: "02", title: "Select & Capture", desc: "Press your hotkey and drag over any equation or content." },
  { num: "03", title: "Copy & Paste", desc: "The converted LaTeX/text is instantly on your clipboard." },
];

export default function SnipPage() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      {/* Hero */}
      <section className="pt-40 pb-24 px-6 bg-gradient-to-br from-[#f0f4ff] to-white">
        <div className="max-w-5xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-blue-100 text-blue-700 text-sm font-bold mb-6">
              <Scissors className="w-4 h-4" /> Scriptant Snip
            </span>
            <h1 className="text-5xl md:text-7xl font-black text-gray-900 leading-tight mb-6">
              Snip Any Equation.<br />
              <span className="text-[#2E5A88]">Instantly.</span>
            </h1>
            <p className="text-xl text-gray-500 max-w-2xl mx-auto mb-10 leading-relaxed">
              The world's fastest screenshot-to-LaTeX converter. Capture math, tables, and scientific notation from anywhere on your screen.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <a href="/login?mode=signup">
                <Button size="lg" className="bg-[#2E5A88] hover:bg-[#244d77] text-white px-10 py-6 text-lg rounded-full font-bold shadow-xl">
                  Download Free <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </a>
              <Button size="lg" variant="outline" className="border-gray-200 px-10 py-6 text-lg rounded-full font-bold">
                View Demo
              </Button>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Features Grid */}
      <section className="py-24 px-6 bg-white">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-black text-gray-900 text-center mb-4">Everything You Need</h2>
          <p className="text-gray-500 text-center mb-14 text-lg">Built for researchers, students, and developers.</p>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {features.map((f, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className="flex gap-5 p-8 rounded-2xl border border-gray-100 hover:border-blue-100 hover:shadow-lg transition-all group">
                <div className="w-12 h-12 rounded-xl bg-blue-50 group-hover:bg-[#2E5A88] flex items-center justify-center shrink-0 transition-colors">
                  <f.icon className="w-6 h-6 text-[#2E5A88] group-hover:text-white transition-colors" />
                </div>
                <div>
                  <h3 className="font-bold text-gray-900 text-lg mb-1">{f.title}</h3>
                  <p className="text-gray-500 leading-relaxed">{f.desc}</p>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section className="py-24 px-6 bg-gray-50">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-3xl font-black text-gray-900 mb-14">How It Works</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {steps.map((s, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.15 }} viewport={{ once: true }}
                className="bg-white rounded-2xl p-8 shadow-sm border border-gray-100 text-left">
                <span className="text-5xl font-black text-blue-50 block mb-4">{s.num}</span>
                <h3 className="text-xl font-bold text-gray-900 mb-2">{s.title}</h3>
                <p className="text-gray-500">{s.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-24 px-6 bg-[#2E5A88] text-white text-center">
        <div className="max-w-2xl mx-auto">
          <h2 className="text-4xl font-black mb-4">Ready to Snip?</h2>
          <p className="text-blue-200 mb-8 text-lg">Join thousands of researchers saving hours every week.</p>
          <a href="/login?mode=signup">
            <Button size="lg" className="bg-white text-[#2E5A88] hover:bg-blue-50 px-12 py-6 text-lg rounded-full font-black">
              Get Snip Free
            </Button>
          </a>
        </div>
      </section>

      <Footer />
    </div>
  );
}
