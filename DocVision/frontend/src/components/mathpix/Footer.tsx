import { Github, Twitter, Linkedin, ExternalLink } from "lucide-react";

const footerLinks = {
  Solutions: ["Snip Web", "Snipping Tool", "Chrome Extension", "Enterprise API", "Secure Cloud"],
  Verticals: ["Researchers", "Software Devs", "STEM Educators", "Accessibility", "Publishing"],
  Technology: ["Math OCR", "Handwriting AI", "Table Analysis", "Chemical OCR", "LaTeX Engine"],
  Company: ["Our Mission", "Latest Blog", "Careers", "Press Kit", "Contact Support"],
};

export default function Footer() {
  return (
    <footer className="bg-slate-900 text-slate-400 overflow-hidden border-t border-slate-800">
      <div className="max-w-7xl mx-auto px-6 py-24">
        <div className="grid grid-cols-2 lg:grid-cols-6 gap-12 mb-20">
          
          {/* Brand Identity */}
          <div className="col-span-2 space-y-8">
            <div className="flex items-center gap-3">
              <div className="p-2 bg-byc-teal/10 rounded-xl border border-byc-teal/20">
                <img src="/logo.png" alt="Logo" className="h-8 w-auto grayscale brightness-200" />
              </div>
              <span className="text-2xl font-black text-white tracking-tighter">Scriptant.</span>
            </div>
            <p className="text-slate-500 font-medium leading-relaxed max-w-sm">
              The gold standard in scientific OCR technology. Empowering the world's leading researchers to transform complex notation into structured data.
            </p>
            <div className="flex items-center gap-4">
              {[Twitter, Github, Linkedin].map((Icon, i) => (
                <a
                  key={i}
                  href="#"
                  className="w-12 h-12 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-slate-400 hover:text-byc-teal hover:border-byc-teal hover:shadow-2xl hover:shadow-byc-teal/20 transition-all duration-300"
                >
                  <Icon className="w-5 h-5" />
                </a>
              ))}
            </div>
          </div>

          {/* Nav Links */}
          {Object.entries(footerLinks).map(([cat, links]) => (
             <div key={cat} className="space-y-6">
                <h4 className="text-sm font-black text-white uppercase tracking-[0.2em]">{cat}</h4>
                <ul className="space-y-4">
                  {links.map(link => (
                    <li key={link}>
                       <a href="#" className="text-sm font-bold text-slate-500 hover:text-byc-teal transition-all flex items-center group">
                          {link}
                          <ExternalLink className="w-3 h-3 ml-2 opacity-0 group-hover:opacity-100 -translate-y-1 group-hover:translate-x-0.5 group-hover:translate-y-0 transition-all" />
                       </a>
                    </li>
                  ))}
                </ul>
             </div>
          ))}
        </div>

        <div className="pt-12 border-t border-slate-800 flex flex-col md:flex-row justify-between items-center gap-8">
          <div className="flex items-center gap-2 cursor-pointer group">
             <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
             <span className="text-xs font-black text-slate-500 uppercase tracking-widest group-hover:text-emerald-500 transition-colors">All Systems Operational</span>
          </div>

          <p className="text-xs font-bold text-slate-600 uppercase tracking-[0.2em]">
            © 2024 Scriptant Inc. · Crafted with <span className="text-rose-500 px-1">♥</span> for Science.
          </p>

          <div className="flex gap-8">
            {["Privacy", "Terms", "SLA"].map((item) => (
              <a key={item} href="#" className="text-xs font-black text-slate-600 hover:text-white uppercase tracking-widest transition-colors">
                {item}
              </a>
            ))}
          </div>
        </div>
      </div>
    </footer>
  );
}
