import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import Navbar from "@/components/mathpix/Navbar";
import Footer from "@/components/mathpix/Footer";
import { Chrome, Globe, BrainCircuit, ClipboardCopy, ArrowRight } from "lucide-react";

const features = [
  { icon: Chrome, title: "Works Everywhere", desc: "Runs on any website in Chrome — research papers, Wikipedia, StackOverflow, PDFs in-browser, and more." },
  { icon: BrainCircuit, title: "AI-Powered Recognition", desc: "Our on-device AI model recognizes math, tables, and diagrams even on poorly rendered web pages." },
  { icon: ClipboardCopy, title: "Instant Clipboard", desc: "One click sends the converted LaTeX or Markdown directly to your clipboard — ready to paste anywhere." },
  { icon: Globe, title: "No Upload Required", desc: "Processing happens locally in your browser. Your content never leaves your machine." },
];

export default function ChromeExtensionPage() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      {/* Hero */}
      <section className="pt-40 pb-24 px-6 bg-gradient-to-br from-[#f0fff4] to-white">
        <div className="max-w-5xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-green-100 text-green-700 text-sm font-bold mb-6">
              <Chrome className="w-4 h-4" /> Chrome Extension
            </span>
            <h1 className="text-5xl md:text-7xl font-black text-gray-900 leading-tight mb-6">
              Extract from<br />
              <span className="text-green-600">Any Website.</span>
            </h1>
            <p className="text-xl text-gray-500 max-w-2xl mx-auto mb-10 leading-relaxed">
              The Scriptant Chrome Extension brings AI-powered document extraction directly into your browser. No switching apps — just right-click and capture.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <a href="/login?mode=signup">
                <Button size="lg" className="bg-green-600 hover:bg-green-700 text-white px-10 py-6 text-lg rounded-full font-bold shadow-xl">
                  Add to Chrome <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </a>
              <Button size="lg" variant="outline" className="border-gray-200 px-10 py-6 text-lg rounded-full font-bold">
                View Screenshots
              </Button>
            </div>
            <p className="text-sm text-gray-400 mt-4">Free · 50,000+ users · 4.9 ★</p>
          </motion.div>
        </div>
      </section>

      {/* Features */}
      <section className="py-24 px-6 bg-white">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-black text-gray-900 text-center mb-14">Supercharge Your Browser</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {features.map((f, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className="flex gap-5 p-8 rounded-2xl border border-gray-100 hover:shadow-lg transition-all group hover:border-green-100">
                <div className="w-12 h-12 rounded-xl bg-green-50 group-hover:bg-green-600 flex items-center justify-center shrink-0 transition-colors">
                  <f.icon className="w-6 h-6 text-green-600 group-hover:text-white transition-colors" />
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

      {/* Steps */}
      <section className="py-24 px-6 bg-gray-50">
        <div className="max-w-3xl mx-auto text-center">
          <h2 className="text-3xl font-black text-gray-900 mb-14">Install in Seconds</h2>
          <div className="flex flex-col gap-4">
            {["Go to the Chrome Web Store and search 'Scriptant'", "Click 'Add to Chrome' and confirm permissions", "Visit any page with math or tables and click the Scriptant icon", "Your content is instantly converted and copied to clipboard!"].map((s, i) => (
              <motion.div key={i} initial={{ opacity: 0, x: -20 }} whileInView={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className="flex items-center gap-4 bg-white rounded-xl px-6 py-4 border border-gray-100 shadow-sm text-left">
                <span className="w-8 h-8 rounded-full bg-green-600 text-white text-sm font-black flex items-center justify-center shrink-0">{i + 1}</span>
                <p className="text-gray-700 font-medium">{s}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-24 px-6 bg-green-600 text-white text-center">
        <div className="max-w-2xl mx-auto">
          <h2 className="text-4xl font-black mb-4">Add to Chrome Today</h2>
          <p className="text-green-100 mb-8 text-lg">Free forever. No account required for basic use.</p>
          <a href="/login?mode=signup">
            <Button size="lg" className="bg-white text-green-700 hover:bg-green-50 px-12 py-6 text-lg rounded-full font-black">
              Install Extension
            </Button>
          </a>
        </div>
      </section>

      <Footer />
    </div>
  );
}
