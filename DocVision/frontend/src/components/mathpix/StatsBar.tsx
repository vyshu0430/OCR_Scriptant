import { motion } from "framer-motion";

const stats = [
  { value: "3M+", label: "Active Users" },
  { value: "5B+", label: "Pages Converted" },
  { value: "3B+", label: "Images Processed" },
  { value: "60+", label: "Global Languages" },
];

export default function StatsBar() {
  return (
    <section className="py-20 bg-slate-900 overflow-hidden relative">
      {/* Decorative gradient overlay */}
      <div className="absolute inset-0 bg-gradient-to-r from-byc-teal/5 to-transparent pointer-events-none" />
      
      <div className="max-w-7xl mx-auto px-6 relative z-10">
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-12 text-center">
          {stats.map((stat, i) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, scale: 0.9 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1, duration: 0.5 }}
              className="space-y-4 group"
            >
              <div className="text-5xl md:text-6xl font-black text-byc-teal tracking-tighter group-hover:scale-110 transition-transform">
                {stat.value}
              </div>
              <div className="w-8 h-1 bg-white/20 mx-auto rounded-full group-hover:w-16 group-hover:bg-byc-teal transition-all" />
              <div className="text-sm font-bold text-slate-400 uppercase tracking-[0.2em]">
                {stat.label}
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
