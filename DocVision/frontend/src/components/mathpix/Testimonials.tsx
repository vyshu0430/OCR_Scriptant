import { Heart, Quote } from "lucide-react";
import { motion } from "framer-motion";

const testimonials = [
  {
    name: "Andy Matuschak",
    handle: "@andy_matuschak",
    avatarBg: "bg-purple-100 text-purple-600",
    content: "Scriptant claims to offer PDF → LaTeX / Markdown conversion. I was skeptical… but the results are quite amazing!",
    likes: 663,
    date: "May 2023",
  },
  {
    name: "Sean Carroll",
    handle: "@seanmcarroll",
    avatarBg: "bg-blue-100 text-blue-600",
    content: "This is changing my life. Scriptant's \"Snip\" will let you screenshot an equation and return LaTeX code. Works passably on handwriting and nearly flawlessly on PDF equations.",
    likes: 2167,
    date: "June 2019",
  },
  {
    name: "Daniel Gross",
    handle: "@danielgross",
    avatarBg: "bg-emerald-100 text-emerald-600",
    content: "An old idea, but I really like talking with PDFs instead of reading them. I use Scriptant to extract the text, and it does the best job of preserving tables.",
    likes: 333,
    date: "April 2023",
  },
  {
    name: "Kareem Carr",
    handle: "@kareem_carr",
    avatarBg: "bg-rose-100 text-rose-600",
    content: "It's amazing how long it took humanity to realize that no human should ever create a LaTeX document from scratch. One of the greatest mathematical discoveries.",
    likes: 631,
    date: "Sept 2023",
  },
];

export default function Testimonials() {
  return (
    <section className="py-24 bg-white overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-20 space-y-6">
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-byc-teal font-black uppercase tracking-[0.3em] text-xs"
          >
            Social Proof
          </motion.p>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="text-4xl md:text-6xl font-black text-slate-900 leading-tight"
          >
            Love for <span className="text-byc-teal">Scriptant</span>
          </motion.h2>
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="w-24 h-2 bg-byc-teal mx-auto rounded-full"
          />
        </div>

        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-8">
          {testimonials.map((t, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className="group relative bg-white p-8 rounded-[2.5rem] border border-slate-100 shadow-sm hover:shadow-2xl hover:-translate-y-3 transition-all duration-500 flex flex-col justify-between"
            >
              {/* Floating Quote Icon */}
              <div className="absolute -top-4 -right-4 w-10 h-10 rounded-full bg-byc-teal flex items-center justify-center text-white shadow-lg group-hover:scale-110 transition-transform">
                <Quote className="w-5 h-5 fill-white" />
              </div>

              <div className="space-y-6">
                <div className="flex items-center gap-4">
                  <div className={`w-12 h-12 rounded-full ${t.avatarBg} flex items-center justify-center font-black text-sm`}>
                    {t.name.split(' ').map(n => n[0]).join('')}
                  </div>
                  <div>
                    <h4 className="font-bold text-slate-900 group-hover:text-byc-teal transition-colors">{t.name}</h4>
                    <p className="text-xs text-slate-400 font-bold">{t.handle}</p>
                  </div>
                </div>

                <p className="text-slate-500 font-medium leading-relaxed italic">
                  "{t.content}"
                </p>
              </div>

              <div className="mt-8 pt-6 border-t border-slate-50 flex items-center justify-between">
                <div className="flex items-center gap-2 group/likes">
                  <Heart className="w-4 h-4 text-rose-500 group-hover/likes:scale-125 transition-transform" fill="#f43f5e" />
                  <span className="text-xs font-black text-slate-400">{t.likes.toLocaleString()}</span>
                </div>
                <span className="text-[10px] font-black text-slate-300 uppercase tracking-widest">{t.date}</span>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
