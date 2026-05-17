import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import Navbar from "@/components/mathpix/Navbar";
import Footer from "@/components/mathpix/Footer";
import { Code2, Zap, Globe, Shield, ArrowRight, CheckCircle } from "lucide-react";

const plans = [
  { name: "Free", price: "$0", limit: "100 req/month", features: ["LaTeX & MathML output", "PNG, JPEG input", "REST API access", "Basic support"] },
  { name: "Starter", price: "$29", limit: "10,000 req/month", features: ["Everything in Free", "PDF & DOCX input", "Table extraction", "Priority support"], popular: false },
  { name: "Pro", price: "$99", limit: "100,000 req/month", features: ["Everything in Starter", "Batch processing", "Webhooks", "Dedicated account manager"], popular: true },
];

export default function ConvertAPIPage() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      {/* Hero */}
      <section className="pt-40 pb-24 px-6 bg-gradient-to-br from-[#fff7f0] to-white">
        <div className="max-w-5xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-orange-100 text-orange-700 text-sm font-bold mb-6">
              <Code2 className="w-4 h-4" /> Convert API
            </span>
            <h1 className="text-5xl md:text-7xl font-black text-gray-900 leading-tight mb-6">
              Convert at Scale.<br />
              <span className="text-orange-500">Via API.</span>
            </h1>
            <p className="text-xl text-gray-500 max-w-2xl mx-auto mb-10 leading-relaxed">
              A powerful REST API that converts images, PDFs, and documents into structured LaTeX, Markdown, JSON, or plain text. Integrate in minutes.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <a href="/login?mode=signup">
                <Button size="lg" className="bg-orange-500 hover:bg-orange-600 text-white px-10 py-6 text-lg rounded-full font-bold shadow-xl">
                  Get API Key <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </a>
              <Button size="lg" variant="outline" className="border-gray-200 px-10 py-6 text-lg rounded-full font-bold">
                Read Docs
              </Button>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Code Sample */}
      <section className="py-24 px-6 bg-gray-900">
        <div className="max-w-3xl mx-auto">
          <h2 className="text-3xl font-black text-white text-center mb-12">Simple Integration</h2>
          <div className="rounded-2xl overflow-hidden border border-white/10">
            <div className="flex items-center gap-2 px-5 py-3 bg-white/5 border-b border-white/10">
              <span className="w-3 h-3 rounded-full bg-red-400"></span>
              <span className="w-3 h-3 rounded-full bg-yellow-400"></span>
              <span className="w-3 h-3 rounded-full bg-green-400"></span>
              <span className="ml-3 text-white/40 text-xs font-mono">example.py</span>
            </div>
            <pre className="text-sm text-green-300 font-mono p-6 overflow-x-auto leading-relaxed bg-gray-950">
{`import requests

api_key = "YOUR_API_KEY"
image_path = "equation.png"

with open(image_path, "rb") as f:
    response = requests.post(
        "https://api.scriptant.ai/v1/convert",
        headers={"Authorization": f"Bearer {api_key}"},
        files={"image": f},
        data={"output_formats": ["latex", "text"]}
    )

result = response.json()
print(result["latex"])
# Output: \\frac{d}{dx}\\left(x^n\\right) = nx^{n-1}`}
            </pre>
          </div>
        </div>
      </section>

      {/* Features row */}
      <section className="py-24 px-6 bg-white">
        <div className="max-w-5xl mx-auto">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            {[
              { icon: Zap, label: "< 500ms", sub: "Average response time" },
              { icon: Globe, label: "99.9%", sub: "Uptime SLA" },
              { icon: Shield, label: "SOC 2", sub: "Security compliant" },
              { icon: Code2, label: "REST", sub: "Simple HTTP API" },
            ].map((s, i) => (
              <div key={i} className="text-center p-6 rounded-2xl border border-gray-100">
                <s.icon className="w-8 h-8 text-orange-500 mx-auto mb-3" />
                <p className="text-2xl font-black text-gray-900">{s.label}</p>
                <p className="text-sm text-gray-400 mt-1">{s.sub}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Pricing */}
      <section className="py-24 px-6 bg-gray-50">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-3xl font-black text-gray-900 mb-14">Simple, Usage-Based Pricing</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {plans.map((p, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className={`rounded-2xl p-8 text-left border ${p.popular ? "bg-orange-500 text-white border-orange-500 shadow-2xl shadow-orange-200 scale-105" : "bg-white border-gray-200"}`}>
                {p.popular && <span className="text-xs font-black uppercase tracking-widest bg-white/20 px-3 py-1 rounded-full mb-4 inline-block">Most Popular</span>}
                <p className={`text-sm font-bold mb-1 ${p.popular ? "text-orange-100" : "text-gray-500"}`}>{p.name}</p>
                <p className={`text-4xl font-black mb-1 ${p.popular ? "text-white" : "text-gray-900"}`}>{p.price}<span className="text-sm font-normal">/mo</span></p>
                <p className={`text-sm mb-6 ${p.popular ? "text-orange-100" : "text-gray-400"}`}>{p.limit}</p>
                <ul className="space-y-3">
                  {p.features.map((f, j) => (
                    <li key={j} className="flex items-center gap-2 text-sm">
                      <CheckCircle className={`w-4 h-4 shrink-0 ${p.popular ? "text-white" : "text-orange-500"}`} />
                      <span className={p.popular ? "text-white" : "text-gray-700"}>{f}</span>
                    </li>
                  ))}
                </ul>
                <a href="/login?mode=signup">
                  <Button className={`w-full mt-8 rounded-xl font-bold ${p.popular ? "bg-white text-orange-600 hover:bg-orange-50" : "bg-orange-500 text-white hover:bg-orange-600"}`}>
                    Get Started
                  </Button>
                </a>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      <Footer />
    </div>
  );
}
