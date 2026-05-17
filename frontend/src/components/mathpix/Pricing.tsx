import { Check, X, Leaf, Bookmark, Crown, Rocket, ShieldCheck, RefreshCw, Headphones, Award, Tag } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useState } from "react";
import { motion } from "framer-motion";

const plans = [
  {
    name: "Free",
    icon: Leaf,
    color: "emerald",
    desc: "For beginners getting started",
    monthly: 0,
    yearly: 0,
    features: [
      { text: "2 Extraction Credits", included: true },
      { text: "Basic Layout Analysis", included: true },
      { text: "Standard OCR Engine", included: true },
      { text: "Markdown & TXT Export", included: true },
      { text: "No Batch Processing", included: false },
    ],
    cta: "Get Started",
    highlight: false,
    outline: true
  },
  {
    name: "Basic",
    icon: Bookmark,
    color: "blue",
    desc: "For consistent learners",
    monthly: 199,
    yearly: 159,
    oldMonthly: 249,
    save: "20%",
    features: [
      { text: "75 Extraction Credits", included: true },
      { text: "Advanced Layout Analysis", included: true },
      { text: "High-Accuracy OCR", included: true },
      { text: "Word & PDF Export", included: true },
      { text: "No API Access", included: false },
    ],
    cta: "Choose Basic",
    highlight: false,
    outline: true
  },
  {
    name: "Premium",
    icon: Crown,
    color: "emerald",
    iconColor: "purple",
    desc: "For serious achievers",
    monthly: 299,
    yearly: 239,
    oldMonthly: 399,
    save: "25%",
    features: [
      { text: "120 Extraction Credits", included: true },
      { text: "Table & Formula Extraction", included: true },
      { text: "Handwriting Recognition", included: true },
      { text: "Batch File Processing", included: true },
      { text: "Cloud History Sync", included: true },
      { text: "Priority Email Support", included: true },
    ],
    cta: "Choose Premium",
    highlight: true,
    badge: "MOST POPULAR"
  },
  {
    name: "Pro",
    icon: Rocket,
    color: "orange",
    desc: "For dedicated champions",
    monthly: 499,
    yearly: 399,
    oldMonthly: 599,
    save: "17%",
    features: [
      { text: "500 Extraction Credits", included: true },
      { text: "Enterprise VLM Backend", included: true },
      { text: "Full API Access (BETA)", included: true },
      { text: "Custom Prompting Support", included: true },
      { text: "Unlimited Collections", included: true },
      { text: "Dedicated Support", included: true },
      { text: "Priority Processing", included: true },
    ],
    cta: "Choose Pro",
    highlight: false,
    outline: true
  },
];

const stats = [
  { icon: ShieldCheck, title: "Secure Payments", desc: "100% secure payment processing", color: "emerald" },
  { icon: RefreshCw, title: "Easy Cancellation", desc: "Cancel anytime, no hidden charges", color: "blue" },
  { icon: Headphones, title: "24/7 Support", desc: "Get help whenever you need it", color: "purple" },
  { icon: Award, title: "Best Quality", desc: "Premium content you can trust", color: "orange" },
];

export default function Pricing() {
  const [annual, setAnnual] = useState(false);

  return (
    <section id="pricing" className="py-24 bg-[#fcfdfe] overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        
        {/* Header */}
        <div className="text-center mb-16 space-y-4">
          <div className="inline-flex items-center gap-2 px-3 py-1 bg-emerald-50 text-emerald-600 rounded-full text-[10px] font-black uppercase tracking-widest border border-emerald-100 mb-2">
            <Tag className="w-3 h-3" />
            Pricing Plans
          </div>
          <h2 className="text-4xl md:text-5xl font-black text-slate-900">
            Choose the plan that's right for you
          </h2>
          <p className="text-slate-500 text-lg font-medium">
            Unlock all features and take your learning to the next level.
          </p>

          {/* Toggle */}
          <div className="flex items-center justify-center gap-4 pt-6">
            <span className={`text-sm font-bold ${!annual ? "text-slate-900" : "text-slate-400"}`}>Monthly</span>
            <button
              onClick={() => setAnnual(!annual)}
              className="w-14 h-7 bg-emerald-600 rounded-full relative p-1 transition-colors"
            >
              <motion.div
                animate={{ x: annual ? 28 : 0 }}
                className="w-5 h-5 bg-white rounded-full shadow-sm"
              />
            </button>
            <div className="flex items-center gap-2">
              <span className={`text-sm font-bold ${annual ? "text-slate-900" : "text-slate-400"}`}>Yearly</span>
              <span className="bg-emerald-100 text-emerald-600 px-2 py-0.5 rounded-full text-[10px] font-black">Save 20%</span>
            </div>
          </div>
        </div>

        {/* Pricing Cards */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-16">
          {plans.map((plan, i) => (
            <motion.div
              key={plan.name}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className={`relative bg-white rounded-[2rem] p-8 border transition-all duration-300 hover:shadow-xl group flex flex-col ${
                plan.highlight ? "border-emerald-500 ring-4 ring-emerald-50" : "border-slate-100"
              }`}
            >
              {plan.badge && (
                <div className="absolute -top-3 left-1/2 -translate-x-1/2 bg-emerald-600 text-white text-[10px] font-black px-3 py-1 rounded-md flex items-center gap-1">
                  ★ {plan.badge}
                </div>
              )}

              {/* Icon & Title */}
              <div className="text-center mb-6 space-y-4">
                <div className={`w-16 h-16 mx-auto rounded-full flex items-center justify-center ${
                  plan.iconColor === 'purple' ? 'bg-purple-50 text-purple-500' : 
                  plan.color === 'emerald' ? 'bg-emerald-50 text-emerald-500' :
                  plan.color === 'blue' ? 'bg-blue-50 text-blue-500' : 'bg-orange-50 text-orange-500'
                }`}>
                  <plan.icon className="w-8 h-8" />
                </div>
                <div className="space-y-1">
                  <h3 className="text-2xl font-black text-slate-900">{plan.name}</h3>
                  <p className="text-xs text-slate-400 font-bold">{plan.desc}</p>
                </div>
              </div>

              {/* Price */}
              <div className="text-center mb-8">
                <div className="flex items-center justify-center gap-1">
                   <span className="text-4xl font-black text-slate-900">₹{annual ? plan.yearly : plan.monthly}</span>
                </div>
                <div className="text-xs text-slate-400 font-bold mt-1">/ month</div>
                {(annual && plan.oldMonthly) && (
                  <div className="flex items-center justify-center gap-2 mt-2">
                    <span className="text-slate-300 line-through text-xs font-bold">₹{plan.oldMonthly}</span>
                    <span className={`text-[10px] font-black px-2 py-0.5 rounded-full ${
                      plan.color === 'blue' ? 'bg-blue-100 text-blue-600' : 
                      plan.color === 'emerald' ? 'bg-emerald-100 text-emerald-600' : 'bg-orange-100 text-orange-600'
                    }`}>Save {plan.save}</span>
                  </div>
                )}
              </div>

              {/* CTA */}
              <div className="mb-8">
                <a href="/login?mode=signup" className="w-full">
                  <Button
                    variant={plan.highlight ? "default" : "outline"}
                    className={`w-full h-12 rounded-2xl font-black transition-all ${
                      plan.highlight ? "bg-emerald-600 hover:bg-emerald-700 text-white" : 
                      plan.color === 'emerald' ? 'border-emerald-600 text-emerald-600 hover:bg-emerald-50' :
                      plan.color === 'blue' ? 'border-blue-600 text-blue-600 hover:bg-blue-50' :
                      'border-orange-500 text-orange-600 hover:bg-orange-50'
                    }`}
                  >
                    {plan.cta}
                  </Button>
                </a>
              </div>

              {/* Features */}
              <ul className="space-y-4 flex-1">
                {plan.features.map((feature, idx) => (
                  <li key={idx} className="flex items-center gap-3">
                    <div className={`w-5 h-5 rounded-full flex items-center justify-center flex-shrink-0 ${
                      feature.included ? (
                        plan.color === 'blue' ? 'bg-blue-50 text-blue-500' : 
                        plan.color === 'emerald' ? 'bg-emerald-50 text-emerald-500' : 'bg-orange-50 text-orange-500'
                      ) : 'bg-slate-100 text-slate-400'
                    }`}>
                      {feature.included ? <Check className="w-3 h-3" strokeWidth={4} /> : <X className="w-3 h-3" strokeWidth={4} />}
                    </div>
                    <span className={`text-xs font-bold ${feature.included ? 'text-slate-600' : 'text-slate-400'}`}>
                      {feature.text}
                    </span>
                  </li>
                ))}
              </ul>
            </motion.div>
          ))}
        </div>

        {/* Footer Stats Bar */}
        <div className="bg-white rounded-[2.5rem] p-8 shadow-sm border border-slate-50">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {stats.map((stat, i) => (
              <div key={i} className="flex items-center gap-4">
                <div className={`w-14 h-14 rounded-full flex items-center justify-center flex-shrink-0 ${
                  stat.color === 'emerald' ? 'bg-emerald-50 text-emerald-500' :
                  stat.color === 'blue' ? 'bg-blue-50 text-blue-500' :
                  stat.color === 'purple' ? 'bg-purple-50 text-purple-500' : 'bg-orange-50 text-orange-500'
                }`}>
                  <stat.icon className="w-6 h-6" />
                </div>
                <div>
                  <h4 className="text-sm font-black text-slate-900">{stat.title}</h4>
                  <p className="text-xs text-slate-400 font-bold leading-tight">{stat.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>

      </div>
    </section>
  );
}
