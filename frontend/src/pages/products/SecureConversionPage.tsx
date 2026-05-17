import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import Navbar from "@/components/mathpix/Navbar";
import Footer from "@/components/mathpix/Footer";
import { Lock, Server, Eye, FileCheck, ArrowRight, ShieldCheck } from "lucide-react";

const features = [
  { icon: Lock, title: "End-to-End Encryption", desc: "All documents are encrypted in transit and at rest using AES-256 and TLS 1.3." },
  { icon: Server, title: "On-Premise Deployment", desc: "Deploy entirely within your own infrastructure — no data ever leaves your network." },
  { icon: Eye, title: "Zero Data Retention", desc: "Documents are processed and immediately discarded. We never store your content." },
  { icon: FileCheck, title: "Compliance Ready", desc: "SOC 2 Type II, HIPAA, and GDPR compliant out of the box." },
];

export default function SecureConversionPage() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      {/* Hero */}
      <section className="pt-40 pb-24 px-6 bg-gradient-to-br from-[#f0f4ff] via-[#f5f5ff] to-white">
        <div className="max-w-5xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-indigo-100 text-indigo-700 text-sm font-bold mb-6">
              <ShieldCheck className="w-4 h-4" /> Secure Conversion Service
            </span>
            <h1 className="text-5xl md:text-7xl font-black text-gray-900 leading-tight mb-6">
              Enterprise-Grade.<br />
              <span className="text-indigo-600">Zero Compromise.</span>
            </h1>
            <p className="text-xl text-gray-500 max-w-2xl mx-auto mb-10 leading-relaxed">
              For organizations handling sensitive documents — legal, medical, financial — our Secure Conversion Service provides the highest levels of data protection and compliance.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <a href="/login?mode=signup">
                <Button size="lg" className="bg-indigo-600 hover:bg-indigo-700 text-white px-10 py-6 text-lg rounded-full font-bold shadow-xl">
                  Talk to Sales <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </a>
              <Button size="lg" variant="outline" className="border-gray-200 px-10 py-6 text-lg rounded-full font-bold">
                Request Demo
              </Button>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Trust Badges */}
      <section className="py-12 px-6 bg-gray-900">
        <div className="max-w-4xl mx-auto flex flex-wrap justify-center gap-8 text-center">
          {["SOC 2 Type II", "HIPAA Compliant", "GDPR Ready", "ISO 27001", "AES-256 Encrypted"].map((badge, i) => (
            <div key={i} className="flex items-center gap-2 text-white/80 text-sm font-bold">
              <ShieldCheck className="w-4 h-4 text-indigo-400" />
              {badge}
            </div>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="py-24 px-6 bg-white">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-black text-gray-900 text-center mb-4">Built for the Most Sensitive Data</h2>
          <p className="text-gray-500 text-center mb-14 text-lg">Trusted by hospitals, law firms, and financial institutions.</p>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {features.map((f, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className="flex gap-5 p-8 rounded-2xl border border-gray-100 hover:shadow-lg transition-all group hover:border-indigo-100">
                <div className="w-12 h-12 rounded-xl bg-indigo-50 group-hover:bg-indigo-600 flex items-center justify-center shrink-0 transition-colors">
                  <f.icon className="w-6 h-6 text-indigo-600 group-hover:text-white transition-colors" />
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

      {/* Deployment Options */}
      <section className="py-24 px-6 bg-gray-50">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-3xl font-black text-gray-900 mb-14">Flexible Deployment Options</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[
              { title: "Cloud (Private)", desc: "Dedicated cloud environment isolated from other customers. Full encryption.", badge: "Most Popular" },
              { title: "On-Premise", desc: "Deployed entirely within your data center. No internet connectivity required.", badge: "Max Security" },
              { title: "Hybrid", desc: "Process sensitive data on-prem, less-sensitive data in our secure cloud.", badge: "Flexible" },
            ].map((opt, i) => (
              <motion.div key={i} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className="bg-white rounded-2xl p-8 border border-gray-200 text-left hover:shadow-lg transition-all">
                <span className="text-xs font-black uppercase tracking-widest text-indigo-600 bg-indigo-50 px-3 py-1 rounded-full mb-4 inline-block">{opt.badge}</span>
                <h3 className="text-xl font-black text-gray-900 mb-3">{opt.title}</h3>
                <p className="text-gray-500 leading-relaxed">{opt.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-24 px-6 bg-indigo-600 text-white text-center">
        <div className="max-w-2xl mx-auto">
          <ShieldCheck className="w-16 h-16 text-indigo-200 mx-auto mb-6" />
          <h2 className="text-4xl font-black mb-4">Your Data Stays Yours</h2>
          <p className="text-indigo-200 mb-8 text-lg">Schedule a security review with our team. No commitment required.</p>
          <a href="/login?mode=signup">
            <Button size="lg" className="bg-white text-indigo-700 hover:bg-indigo-50 px-12 py-6 text-lg rounded-full font-black">
              Schedule a Call
            </Button>
          </a>
        </div>
      </section>

      <Footer />
    </div>
  );
}
