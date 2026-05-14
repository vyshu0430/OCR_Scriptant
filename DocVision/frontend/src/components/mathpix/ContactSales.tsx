import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { CheckCircle2, Send } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";

export default function ContactSales() {
  const [submitted, setSubmitted] = useState(false);
  const [form, setForm] = useState({
    name: "",
    email: "",
    org: "",
    message: "",
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitted(true);
  };

  return (
    <section id="contact" className="py-24 bg-byc-lavender overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="grid lg:grid-cols-2 gap-20 items-center">
          
          {/* Info Side */}
          <div className="space-y-10 order-2 lg:order-1">
             <div className="space-y-6">
                <motion.p
                   initial={{ opacity: 0, y: 10 }}
                   whileInView={{ opacity: 1, y: 0 }}
                   viewport={{ once: true }}
                   className="text-byc-teal font-black uppercase tracking-[0.3em] text-xs"
                >
                   Let's Connect
                </motion.p>
                <motion.h2
                   initial={{ opacity: 0, y: 10 }}
                   whileInView={{ opacity: 1, y: 0 }}
                   viewport={{ once: true }}
                   transition={{ delay: 0.1 }}
                   className="text-4xl md:text-6xl font-black text-slate-900 leading-tight"
                >
                   Talk to our <span className="text-byc-teal">Expert Team</span>
                </motion.h2>
                <motion.div
                   initial={{ opacity: 0, scale: 0 }}
                   whileInView={{ opacity: 1, scale: 1 }}
                   viewport={{ once: true }}
                   transition={{ delay: 0.2 }}
                   className="w-20 h-1.5 bg-byc-teal rounded-full"
                />
             </div>

             <div className="space-y-8">
                <p className="text-slate-500 text-lg md:text-xl font-medium leading-relaxed max-w-lg">
                   Whether you need custom integration support, high-volume pricing, or dedicated on-prem solutions, our team is here to help you scale.
                </p>
                
                <div className="flex items-center gap-6">
                   <div className="w-16 h-16 rounded-full bg-white shadow-xl flex items-center justify-center text-byc-teal animate-bounce">
                      <Send className="w-8 h-8" />
                   </div>
                   <div>
                      <div className="text-sm font-black text-slate-400 uppercase tracking-widest">Typical Response Time</div>
                      <div className="text-xl font-black text-slate-900">&lt; 1 Business Hour</div>
                   </div>
                </div>
             </div>
          </div>

          {/* Form Card Side */}
          <div className="order-1 lg:order-2">
             <AnimatePresence mode="wait">
               {submitted ? (
                 <motion.div
                   key="success"
                   initial={{ opacity: 0, scale: 0.9 }}
                   animate={{ opacity: 1, scale: 1 }}
                   exit={{ opacity: 0, scale: 0.9 }}
                   className="bg-white rounded-[3rem] p-16 text-center shadow-2xl border border-slate-100 space-y-6"
                 >
                   <div className="w-24 h-24 rounded-full bg-slate-50 text-byc-teal flex items-center justify-center mx-auto shadow-inner">
                      <CheckCircle2 className="w-12 h-12" strokeWidth={3} />
                   </div>
                   <h3 className="text-3xl font-black text-slate-900">Message Sent!</h3>
                   <p className="text-slate-500 font-medium">Thank you for reaching out. A Scriptant specialist will contact you shortly.</p>
                   <Button 
                      onClick={() => setSubmitted(false)}
                      variant="ghost" 
                      className="text-byc-teal font-black hover:bg-slate-50"
                   >
                      Send another message
                   </Button>
                 </motion.div>
               ) : (
                 <motion.form
                   key="form"
                   onSubmit={handleSubmit}
                   initial={{ opacity: 0, x: 30 }}
                   whileInView={{ opacity: 1, x: 0 }}
                   viewport={{ once: true }}
                   transition={{ duration: 0.8 }}
                   className="bg-white rounded-[3rem] p-10 md:p-14 shadow-2xl border border-slate-100 space-y-8"
                 >
                   <div className="space-y-6">
                      <div className="grid sm:grid-cols-2 gap-6">
                         <div className="space-y-2">
                            <label className="text-xs font-black text-slate-400 uppercase tracking-widest ml-1">Full Name</label>
                            <Input
                               required
                               placeholder="Deepak Edara"
                               value={form.name}
                               onChange={(e) => setForm({ ...form, name: e.target.value })}
                               className="h-14 rounded-2xl border-slate-100 bg-slate-50 focus:bg-white transition-all text-lg font-medium px-6"
                            />
                         </div>
                         <div className="space-y-2">
                            <label className="text-xs font-black text-slate-400 uppercase tracking-widest ml-1">Work Email</label>
                            <Input
                               type="email"
                               required
                               placeholder="deepak@scriptant.com"
                               value={form.email}
                               onChange={(e) => setForm({ ...form, email: e.target.value })}
                               className="h-14 rounded-2xl border-slate-100 bg-slate-50 focus:bg-white transition-all text-lg font-medium px-6"
                            />
                         </div>
                      </div>

                      <div className="space-y-2">
                         <label className="text-xs font-black text-slate-400 uppercase tracking-widest ml-1">Organization Name</label>
                         <Input
                            required
                            placeholder="Harvard University"
                            value={form.org}
                            onChange={(e) => setForm({ ...form, org: e.target.value })}
                            className="h-14 rounded-2xl border-slate-100 bg-slate-50 focus:bg-white transition-all text-lg font-medium px-6"
                         />
                      </div>

                      <div className="space-y-2">
                         <label className="text-xs font-black text-slate-400 uppercase tracking-widest ml-1">How can we help?</label>
                         <Textarea
                            required
                            placeholder="Tell us about your project..."
                            value={form.message}
                            onChange={(e) => setForm({ ...form, message: e.target.value })}
                            className="rounded-3xl border-slate-100 bg-slate-50 focus:bg-white transition-all text-lg font-medium px-6 py-4 min-h-[150px] resize-none"
                         />
                      </div>
                   </div>

                   <Button
                      type="submit"
                      size="lg"
                      className="w-full bg-byc-teal hover:bg-byc-teal/90 text-white font-black rounded-full py-8 text-xl shadow-xl shadow-byc-teal/30 group"
                   >
                      Submit Message <Send className="w-6 h-6 ml-3 group-hover:translate-x-1 transition-transform" />
                   </Button>
                   
                   <p className="text-center text-xs text-slate-400 font-bold">
                      Protected by 256-bit encryption. No spam, ever.
                   </p>
                 </motion.form>
               )}
             </AnimatePresence>
          </div>
        </div>
      </div>
    </section>
  );
}
