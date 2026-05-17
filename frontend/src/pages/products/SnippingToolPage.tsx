import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import Navbar from "@/components/mathpix/Navbar";
import Footer from "@/components/mathpix/Footer";
import { ScanLine, MousePointer, Layers, FileText, ArrowRight } from "lucide-react";

const features = [
  { icon: ScanLine, title: "Full Page Snipping", desc: "Capture an entire document page or just a region — PDF, web, or desktop app." },
  { icon: MousePointer, title: "Precision Selection", desc: "Pixel-perfect selection tools with zoom & pan for complex scientific diagrams." },
  { icon: Layers, title: "Multi-Block Mode", desc: "Select multiple non-contiguous regions and convert them all at once." },
  { icon: FileText, title: "Structured Output", desc: "Results come back as structured Markdown, LaTeX, or JSON — not just raw text." },
];

export default function SnippingToolPage() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      {/* Hero */}
      <section className="pt-40 pb-24 px-6 bg-gradient-to-br from-[#f5f0ff] to-white">
        <div className="max-w-5xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-purple-100 text-purple-700 text-sm font-bold mb-6">
              <ScanLine className="w-4 h-4" /> Snipping Tool
            </span>
            <h1 className="text-5xl md:text-7xl font-black text-gray-900 leading-tight mb-6">
              Precision Capture.<br />
              <span className="text-purple-700">Zero Noise.</span>
            </h1>
            <p className="text-xl text-gray-500 max-w-2xl mx-auto mb-10 leading-relaxed">
              A professional-grade snipping tool built for scientific documents. Select, extract, and convert complex content with unmatched accuracy.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <a href="/login?mode=signup">
                <Button size="lg" className="bg-purple-700 hover:bg-purple-800 text-white px-10 py-6 text-lg rounded-full font-bold shadow-xl">
                  Try It Free <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </a>
              <Button size="lg" variant="outline" className="border-gray-200 px-10 py-6 text-lg rounded-full font-bold">
                See How It Works
              </Button>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Features */}
      <section className="py-24 px-6 bg-white">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-black text-gray-900 text-center mb-14">Built for Complexity</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {features.map((f, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className="flex gap-5 p-8 rounded-2xl border border-gray-100 hover:shadow-lg transition-all group hover:border-purple-100">
                <div className="w-12 h-12 rounded-xl bg-purple-50 group-hover:bg-purple-700 flex items-center justify-center shrink-0 transition-colors">
                  <f.icon className="w-6 h-6 text-purple-700 group-hover:text-white transition-colors" />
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

      {/* Comparison */}
      <section className="py-24 px-6 bg-gray-50">
        <div className="max-w-3xl mx-auto text-center">
          <h2 className="text-3xl font-black text-gray-900 mb-4">Why Choose Our Snipping Tool?</h2>
          <p className="text-gray-500 mb-12 text-lg">Compared to standard OS snipping tools.</p>
          <div className="overflow-hidden rounded-2xl border border-gray-200 shadow-sm">
            <table className="w-full text-sm">
              <thead className="bg-gray-900 text-white">
                <tr>
                  <th className="text-left px-6 py-4 font-bold">Feature</th>
                  <th className="px-6 py-4 font-bold">OS Default</th>
                  <th className="px-6 py-4 font-bold text-purple-300">Scriptant Tool</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100 bg-white">
                {[
                  ["Math/LaTeX Conversion", "✗", "✓"],
                  ["Table Extraction", "✗", "✓"],
                  ["Multi-Region Select", "✗", "✓"],
                  ["Structured Output", "✗", "✓"],
                  ["Cloud Sync", "✗", "✓"],
                ].map(([feat, os, sc], i) => (
                  <tr key={i} className="hover:bg-gray-50">
                    <td className="px-6 py-4 font-medium text-gray-700">{feat}</td>
                    <td className="px-6 py-4 text-center text-red-400 font-bold">{os}</td>
                    <td className="px-6 py-4 text-center text-purple-700 font-bold">{sc}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-24 px-6 bg-purple-700 text-white text-center">
        <div className="max-w-2xl mx-auto">
          <h2 className="text-4xl font-black mb-4">Start Capturing Smarter</h2>
          <p className="text-purple-200 mb-8 text-lg">Free to try. No credit card required.</p>
          <a href="/login?mode=signup">
            <Button size="lg" className="bg-white text-purple-700 hover:bg-purple-50 px-12 py-6 text-lg rounded-full font-black">
              Download Now
            </Button>
          </a>
        </div>
      </section>

      <Footer />
    </div>
  );
}
