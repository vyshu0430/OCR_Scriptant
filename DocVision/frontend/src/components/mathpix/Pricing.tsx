import { Check } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useState } from "react";
import { motion } from "framer-motion";

const plans = [
  {
    name: "Free",
    monthly: 0,
    annual: 0,
    desc: "For individuals getting started",
    features: [
      "20 snips / month",
      "Basic OCR (images & PDFs)",
      "LaTeX & Markdown export",
      "iOS & Android apps",
      "Community support",
    ],
    cta: "Get Started Free",
    highlight: false,
  },
  {
    name: "Pro",
    monthly: 899,
    annual: 699,
    desc: "For power users and researchers",
    features: [
      "Unlimited snips",
      "Advanced Math OCR",
      "Chemistry recognition",
      "Handwriting recognition",
      "Word, PDF & LaTeX export",
      "Priority support",
      "Cloud sync across devices",
    ],
    cta: "Start Free Trial",
    highlight: true,
  },
  {
    name: "Team",
    monthly: 1799,
    annual: 1399,
    desc: "For teams and organizations",
    features: [
      "Everything in Pro",
      "Team collaboration tools",
      "Shared workspaces",
      "Admin dashboard",
      "SSO / SAML support",
      "Custom integrations",
      "Dedicated support",
    ],
    cta: "Contact Sales",
    highlight: false,
  },
];

export default function Pricing() {
  const [annual, setAnnual] = useState(false);

  return (
    <section id="pricing" className="py-32 bg-white overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-16 space-y-6">
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-byc-teal font-black uppercase tracking-[0.3em] text-xs"
          >
            Flexible Plans
          </motion.p>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="text-4xl md:text-6xl font-black text-slate-900 leading-tight"
          >
            Choose Your <span className="text-byc-teal">Pricing</span>
          </motion.h2>
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="w-24 h-2 bg-byc-teal mx-auto rounded-full"
          />

          {/* BYC Styled Toggle */}
          <div className="flex items-center justify-center gap-4 mt-8">
            <span className={`text-sm font-bold ${!annual ? "text-slate-900" : "text-slate-400"}`}>Monthly</span>
            <button
              onClick={() => setAnnual(!annual)}
              className="w-14 h-7 bg-slate-100 rounded-full relative p-1 transition-colors hover:bg-slate-200"
            >
              <motion.div
                animate={{ x: annual ? 28 : 0 }}
                className="w-5 h-5 bg-byc-teal rounded-full shadow-sm"
              />
            </button>
            <span className={`text-sm font-bold ${annual ? "text-slate-900" : "text-slate-400"}`}>
              Annual <span className="text-byc-teal ml-1">-20%</span>
            </span>
          </div>
        </div>

        <div className="grid lg:grid-cols-3 gap-8 max-w-6xl mx-auto">
          {plans.map((plan, i) => (
            <motion.div
              key={plan.name}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className={`relative p-10 rounded-[2.5rem] border transition-all duration-500 hover:shadow-2xl ${
                plan.highlight 
                  ? "bg-slate-900 border-slate-900 text-white lg:scale-105 shadow-2xl z-10" 
                  : "bg-white border-slate-100 text-slate-900 shadow-sm"
              }`}
            >
              {plan.highlight && (
                 <div className="absolute -top-4 left-1/2 -translate-x-1/2 bg-byc-teal text-white text-[10px] font-black uppercase tracking-[0.2em] px-4 py-1.5 rounded-full shadow-lg">
                    Most Popular
                 </div>
              )}

              <div className="space-y-6 mb-10">
                <h3 className="text-2xl font-black">{plan.name}</h3>
                <p className={`text-sm font-medium ${plan.highlight ? "text-slate-400" : "text-slate-500"}`}>
                  {plan.desc}
                </p>
                <div className="flex items-baseline gap-2">
                  <span className="text-5xl font-black">
                    ₹{annual ? plan.annual : plan.monthly}
                  </span>
                  <span className={`text-sm font-bold ${plan.highlight ? "text-slate-400" : "text-slate-400"}`}>/month</span>
                </div>
              </div>

              <ul className="space-y-4 mb-10">
                {plan.features.map((f, index) => (
                  <li key={index} className="flex items-start gap-3">
                    <div className={`w-5 h-5 rounded-full flex items-center justify-center flex-shrink-0 ${plan.highlight ? "bg-byc-teal/20 text-byc-teal" : "bg-slate-100 text-byc-teal"}`}>
                       <Check className="w-3 h-3" strokeWidth={4} />
                    </div>
                    <span className={`text-sm font-medium ${plan.highlight ? "text-slate-300" : "text-slate-600"}`}>{f}</span>
                  </li>
                ))}
              </ul>

              <a href={plan.cta === "Contact Sales" ? "#" : "/login?mode=signup"} className="w-full">
                <Button
                  size="lg"
                  className={`w-full rounded-full py-7 font-black text-lg transition-all ${
                    plan.highlight 
                      ? "bg-byc-teal hover:bg-byc-teal/90 text-white shadow-lg shadow-byc-teal/20" 
                      : "bg-slate-100 hover:bg-slate-200 text-slate-900"
                  }`}
                >
                  {plan.cta}
                </Button>
              </a>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
