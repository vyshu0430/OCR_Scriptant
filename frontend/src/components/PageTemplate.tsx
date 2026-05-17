import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import Navbar from "@/components/mathpix/Navbar";
import Footer from "@/components/mathpix/Footer";
import { LucideIcon, ArrowRight, CheckCircle } from "lucide-react";

interface Feature {
  icon: LucideIcon;
  title: string;
  desc: string;
}

interface Step {
  title: string;
  desc: string;
}

interface Stat {
  value: string;
  label: string;
}

interface PageTemplateProps {
  badge: string;
  badgeIcon: LucideIcon;
  badgeColor: string;         // e.g. "bg-blue-100 text-blue-700"
  accentColor: string;        // e.g. "text-[#2E5A88]"
  bgGradient: string;         // hero section gradient
  buttonColor: string;        // primary CTA bg
  buttonHover: string;
  ctaBg: string;              // bottom CTA section bg
  ctaTextColor: string;       // bottom CTA body text color
  ctaBtnColor: string;        // bottom CTA button style
  heading: string;
  headingAccent: string;
  subheading: string;
  primaryCta: string;
  secondaryCta: string;
  featuresTitle: string;
  featuresSubtitle: string;
  features: Feature[];
  stepsTitle?: string;
  steps?: Step[];
  stats?: Stat[];
  ctaTitle: string;
  ctaSubtitle: string;
  ctaButton: string;
  ctaHref?: string;
  primaryHref?: string;
  secondaryHref?: string;
  iconBg: string;             // feature icon bg
  iconBgHover: string;
  iconColor: string;
  iconColorHover: string;
  borderHover: string;
}

export default function PageTemplate({
  badge, badgeIcon: BadgeIcon, badgeColor,
  accentColor, bgGradient, buttonColor, buttonHover,
  ctaBg, ctaTextColor, ctaBtnColor,
  heading, headingAccent, subheading, primaryCta, secondaryCta,
  featuresTitle, featuresSubtitle, features,
  stepsTitle, steps, stats,
  ctaTitle, ctaSubtitle, ctaButton, ctaHref = "/login?mode=signup",
  primaryHref = "/login?mode=signup", secondaryHref = "#",
  iconBg, iconBgHover, iconColor, iconColorHover, borderHover,
}: PageTemplateProps) {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      {/* Hero */}
      <section className={`pt-40 pb-24 px-6 ${bgGradient}`}>
        <div className="max-w-5xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <span className={`inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-sm font-bold mb-6 ${badgeColor}`}>
              <BadgeIcon className="w-4 h-4" /> {badge}
            </span>
            <h1 className="text-5xl md:text-7xl font-black text-gray-900 leading-tight mb-6">
              {heading}<br />
              <span className={accentColor}>{headingAccent}</span>
            </h1>
            <p className="text-xl text-gray-500 max-w-2xl mx-auto mb-10 leading-relaxed">{subheading}</p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <a href={primaryHref}>
                <Button size="lg" className={`${buttonColor} ${buttonHover} text-white px-10 py-6 text-lg rounded-full font-bold shadow-xl`}>
                  {primaryCta} <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </a>
              <a href={secondaryHref}>
                <Button size="lg" variant="outline" className="border-gray-200 px-10 py-6 text-lg rounded-full font-bold">
                  {secondaryCta}
                </Button>
              </a>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Stats (optional) */}
      {stats && (
        <section className="py-16 px-6 bg-gray-900">
          <div className="max-w-4xl mx-auto grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
            {stats.map((s, i) => (
              <div key={i}>
                <p className="text-3xl font-black text-white">{s.value}</p>
                <p className="text-sm text-gray-400 mt-1">{s.label}</p>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* Features Grid */}
      <section className="py-24 px-6 bg-white">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-black text-gray-900 text-center mb-4">{featuresTitle}</h2>
          <p className="text-gray-500 text-center mb-14 text-lg">{featuresSubtitle}</p>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {features.map((f, i) => (
              <motion.div key={i}
                initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                className={`flex gap-5 p-8 rounded-2xl border border-gray-100 hover:shadow-lg transition-all group ${borderHover}`}>
                <div className={`w-12 h-12 rounded-xl ${iconBg} ${iconBgHover} flex items-center justify-center shrink-0 transition-colors`}>
                  <f.icon className={`w-6 h-6 ${iconColor} ${iconColorHover} transition-colors`} />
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

      {/* Steps (optional) */}
      {steps && stepsTitle && (
        <section className="py-24 px-6 bg-gray-50">
          <div className="max-w-3xl mx-auto">
            <h2 className="text-3xl font-black text-gray-900 text-center mb-14">{stepsTitle}</h2>
            <div className="flex flex-col gap-4">
              {steps.map((s, i) => (
                <motion.div key={i}
                  initial={{ opacity: 0, x: -20 }} whileInView={{ opacity: 1, x: 0 }}
                  transition={{ delay: i * 0.1 }} viewport={{ once: true }}
                  className="flex items-start gap-4 bg-white rounded-xl px-6 py-5 border border-gray-100 shadow-sm">
                  <span className={`w-8 h-8 rounded-full ${buttonColor} text-white text-sm font-black flex items-center justify-center shrink-0 mt-0.5`}>{i + 1}</span>
                  <div>
                    <h3 className="font-bold text-gray-900">{s.title}</h3>
                    <p className="text-gray-500 text-sm mt-0.5">{s.desc}</p>
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* CTA */}
      <section className={`py-24 px-6 ${ctaBg} text-white text-center`}>
        <div className="max-w-2xl mx-auto">
          <h2 className="text-4xl font-black mb-4">{ctaTitle}</h2>
          <p className={`mb-8 text-lg ${ctaTextColor}`}>{ctaSubtitle}</p>
          <a href={ctaHref}>
            <Button size="lg" className={`${ctaBtnColor} px-12 py-6 text-lg rounded-full font-black`}>
              {ctaButton}
            </Button>
          </a>
        </div>
      </section>

      <Footer />
    </div>
  );
}
