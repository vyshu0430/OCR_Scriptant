import { ArrowUp } from "lucide-react";

export default function Footer() {
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <footer className="bg-[#0b1219] text-white py-20 px-6 font-sans">
      <div className="max-w-7xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-12 mb-20">

          {/* Left Column: Newsletter */}
          <div className="lg:col-span-6 space-y-8">
            <h2 className="text-4xl font-bold tracking-tight">
              Subscribe <span className="italic font-light">Newsletter</span>
            </h2>
            <p className="text-gray-400 text-lg leading-relaxed max-w-md">
              We transform business challenges into AI-powered opportunities with our
              team of dedicated AI engineers, data scientists, and technology
              professionals
            </p>
            <p className="text-gray-500 text-sm">
              By subscribing, you're accept{" "}
              <a href="#" className="text-white underline font-semibold">
                Privacy Policy
              </a>
            </p>
          </div>

          {/* Middle Column: Core Services */}
          <div className="lg:col-span-3 space-y-6 lg:pl-10">
            <h3 className="text-xl font-bold">Core Services</h3>
            <ul className="space-y-4 text-gray-400">
              <li>
                <a href="#" className="hover:text-white transition-colors">
                  AI & LLM Solutions
                </a>
              </li>
              <li>
                <a href="#" className="hover:text-white transition-colors">
                  Engineering & Automation
                </a>
              </li>
              <li>
                <a href="#" className="hover:text-white transition-colors">
                  Data & Cloud Services
                </a>
              </li>
            </ul>
          </div>

          {/* Right Column: Locations & Contact */}
          <div className="lg:col-span-3 space-y-10">
            <div className="space-y-4">
              <h3 className="text-xl font-bold">Locations</h3>
              <p className="text-gray-400 leading-relaxed">
                VFSTR, N block, Guntur,
                <br />
                Andhra Pradesh, India
              </p>
            </div>
            <div className="space-y-4">
              <h3 className="text-xl font-bold">Contact</h3>
              <a
                href="mailto:info@neuraltrixai.com"
                className="text-gray-400 hover:text-white transition-colors block"
              >
                info@neuraltrixai.com
              </a>
            </div>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="relative pt-10 border-t border-gray-800 flex flex-col md:flex-row justify-between items-center gap-6">

          {/* Back to Top Button */}
          <div className="absolute -top-6 left-1/2 -translate-x-1/2">
            <button
              onClick={scrollToTop}
              className="w-12 h-12 bg-white rounded-full flex items-center justify-center text-black hover:bg-gray-200 transition-colors shadow-xl"
            >
              <ArrowUp className="w-6 h-6" />
            </button>
          </div>

          <div className="flex items-center gap-2">
            <p className="text-gray-400 font-semibold">
              © 2025 <span className="text-white">NeuralTrix AI</span>
            </p>
          </div>

          <div className="flex items-center gap-8 text-gray-400 font-semibold">
            <a href="/" className="hover:text-white transition-colors">
              Home
            </a>
            <a href="#" className="hover:text-white transition-colors">
              About
            </a>
            <a href="#" className="hover:text-white transition-colors">
              Privacy Policy
            </a>
            <a href="#" className="hover:text-white transition-colors">
              Contact
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
}
