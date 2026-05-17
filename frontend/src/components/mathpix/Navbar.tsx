import { useState } from "react";
import { Button } from "@/components/ui/button";
import { ChevronDown, Menu, X } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import { Link, useNavigate } from "react-router-dom";

const navItems = [
  {
    label: "Products",
    items: [
      { label: "Snip", href: "/products/snip" },
      { label: "Snipping Tool", href: "/products/snipping-tool" },
      { label: "Chrome Extension", href: "/products/chrome-extension" },
      { label: "Convert API", href: "/products/convert-api" },
      { label: "Secure Conversion Service", href: "/products/secure-conversion" },
    ],
  },
  {
    label: "Use Cases",
    items: [
      { label: "Make Documents Accessible", href: "/use-cases/accessibility" },
      { label: "Process Chemical Documents", href: "/use-cases/chemistry" },
      { label: "Collaborate on Documents", href: "/use-cases/collaboration" },
      { label: "Developer Solutions", href: "/use-cases/developer" },
      { label: "Train Language Models", href: "/use-cases/llm" },
      { label: "Support Academic Research", href: "/use-cases/research" },
    ],
  },
  {
    label: "Features",
    items: [
      { label: "Handwriting Recognition", href: "/features/handwriting" },
      { label: "Digital Ink", href: "/features/digital-ink" },
      { label: "Scriptant Markdown", href: "/features/markdown" },
      { label: "Image Conversion", href: "/features/image-conversion" },
      { label: "PDF Conversion", href: "/features/pdf-conversion" },
      { label: "Table OCR", href: "/features/table-ocr" },
      { label: "PDF Search", href: "/features/pdf-search" },
      { label: "PDF Reader", href: "/features/pdf-reader" },
    ],
  },
  { label: "Pricing", items: [], href: "#pricing" },
  { label: "Company", items: [], href: "https://www.neuraltrixai.com/" },
];

export default function Navbar() {
  const [openMenu, setOpenMenu] = useState<string | null>(null);
  const [mobileOpen, setMobileOpen] = useState(false);
  const navigate = useNavigate();

  const handleNavClick = (e: React.MouseEvent, href: string) => {
    if (href.startsWith("#")) {
      if (window.location.pathname === "/") {
        e.preventDefault();
        const element = document.getElementById(href.substring(1));
        if (element) {
          const offset = 100;
          const bodyRect = document.body.getBoundingClientRect().top;
          const elementRect = element.getBoundingClientRect().top;
          const elementPosition = elementRect - bodyRect;
          const offsetPosition = elementPosition - offset;

          window.scrollTo({
            top: offsetPosition,
            behavior: "smooth",
          });
        }
        setMobileOpen(false);
      } else {
        // If not on home page, navigate to home with hash
        e.preventDefault();
        window.location.href = "/" + href;
        setMobileOpen(false);
      }
    } else if (href.startsWith("/")) {
      // For internal routes, use window.location if not using a complex router setup
      // or if we want to ensure server-side catch-all works
      if (window.location.pathname !== href) {
        e.preventDefault();
        window.location.href = href;
        setMobileOpen(false);
      }
    }
  };

  return (
    <motion.nav
      initial={{ y: -20, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.5 }}
      className="fixed top-4 inset-x-4 max-w-7xl mx-auto z-50 bg-white border border-border/50 shadow-lg hover:shadow-xl transition-shadow rounded-3xl h-20 flex items-center px-6"
    >
      <div className="w-full flex items-center justify-between">
        {/* Logo */}
        <Link to="/" className="flex items-center gap-2 font-bold text-xl text-foreground group">
          <img src="/logo.png" alt="Scriptant Logo" className="h-12 w-auto object-contain mix-blend-multiply dark:mix-blend-normal dark:invert group-hover:scale-105 transition-transform rounded-xl" />
        </Link>

        {/* Desktop Nav */}
        <div className="hidden lg:flex items-center gap-2">
          {navItems.map((item) => (
            <div
              key={item.label}
              className="relative group"
              onMouseEnter={() => item.items.length > 0 && setOpenMenu(item.label)}
              onMouseLeave={() => setOpenMenu(null)}
            >
              {item.items.length > 0 ? (
                <button className="flex items-center gap-2 px-5 py-2.5 text-base font-bold text-muted-foreground hover:text-primary transition-all rounded-full hover:bg-primary/5">
                  {item.label}
                  <ChevronDown className="w-4 h-4 opacity-70 group-hover:rotate-180 transition-transform duration-300" />
                </button>
              ) : (
                <a 
                  href={item.href || "#"} 
                  onClick={(e) => handleNavClick(e, item.href || "#")}
                  className="flex items-center gap-2 px-5 py-2.5 text-base font-bold text-muted-foreground hover:text-primary transition-all rounded-full hover:bg-primary/5"
                >
                  {item.label}
                </a>
              )}
              <AnimatePresence>
                {item.items.length > 0 && openMenu === item.label && (
                  <motion.div
                    initial={{ opacity: 0, y: 15, scale: 0.95 }}
                    animate={{ opacity: 1, y: 0, scale: 1 }}
                    exit={{ opacity: 0, y: 10, scale: 0.95 }}
                    transition={{ duration: 0.2, ease: "easeOut" }}
                    className="absolute top-14 left-0 w-80 bg-white border border-border/50 rounded-2xl shadow-xl py-4 z-50 overflow-hidden"
                  >
                    {item.items.map((sub, idx) => (
                      <motion.div
                        key={sub.label}
                        initial={{ opacity: 0, x: -10 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: idx * 0.03 }}
                      >
                          <a
                            href={sub.href}
                            onClick={(e) => handleNavClick(e, sub.href)}
                            className="block px-6 py-3 text-base text-foreground/80 font-semibold hover:text-primary hover:bg-primary/5 transition-colors"
                          >
                            {sub.label}
                          </a>
                      </motion.div>
                    ))}
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          ))}
        </div>

        {/* CTA */}
        <div className="hidden lg:flex items-center gap-6">
          <a href="/login?mode=login" className="text-base font-bold text-foreground hover:text-primary transition-colors">
            Log in
          </a>
          <a href="/login?mode=signup">
            <Button variant="default" className="bg-primary hover:bg-primary/90 text-primary-foreground px-8 py-3 h-12 text-base rounded-full font-black shadow-lg shadow-primary/20 hover:shadow-xl hover:shadow-primary/30 transition-all">
              Get Started
            </Button>
          </a>
        </div>

        {/* Mobile Toggle */}
        <button className="lg:hidden p-3 rounded-2xl text-foreground hover:bg-primary/5 transition-colors" onClick={() => setMobileOpen(!mobileOpen)}>
          {mobileOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
        </button>
      </div>

      {/* Mobile Menu */}
      <AnimatePresence>
        {mobileOpen && (
          <motion.div
            initial={{ opacity: 0, y: -10, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -10, scale: 0.95 }}
            transition={{ duration: 0.2 }}
            className="absolute top-24 left-0 right-0 bg-white border border-border/50 shadow-2xl rounded-3xl p-8 lg:hidden overflow-hidden origin-top"
          >
            <div className="space-y-2">
              {navItems.map((item) => (
                <div key={item.label}>
                  {item.items.length > 0 ? (
                    <button
                      onClick={() => setOpenMenu(openMenu === item.label ? null : item.label)}
                      className="w-full flex items-center justify-between py-4 px-5 rounded-2xl hover:bg-primary/5 text-lg font-black text-foreground transition-colors"
                    >
                      {item.label}
                      <ChevronDown className={`w-5 h-5 transition-transform duration-300 ${openMenu === item.label ? "rotate-180 text-primary" : ""}`} />
                    </button>
                  ) : (
                    <a
                      href={item.href || "#"}
                      onClick={(e) => handleNavClick(e, item.href || "#")}
                      className="w-full flex items-center justify-between py-4 px-5 rounded-2xl hover:bg-primary/5 text-lg font-black text-foreground transition-colors"
                    >
                      {item.label}
                    </a>
                  )}
                  <AnimatePresence>
                    {openMenu === item.label && item.items.length > 0 && (
                      <motion.div
                        initial={{ height: 0, opacity: 0 }}
                        animate={{ height: "auto", opacity: 1 }}
                        exit={{ height: 0, opacity: 0 }}
                        className="overflow-hidden"
                      >
                        <div className="pl-8 pr-4 py-3 space-y-2">
                          {item.items.map((sub) => (
                            <a
                              key={sub.label}
                              href={sub.href}
                              onClick={(e) => handleNavClick(e, sub.href)}
                              className="block py-3 px-4 text-base font-bold text-muted-foreground hover:text-primary hover:bg-primary/5 rounded-xl transition-colors"
                            >
                              {sub.label}
                            </a>
                          ))}
                        </div>
                      </motion.div>
                    )}
                  </AnimatePresence>
                </div>
              ))}
            </div>
            <div className="mt-8 flex flex-col gap-4 pt-8 border-t border-border/50">
              <a href="/login?mode=login">
                <Button variant="outline" className="w-full rounded-full font-bold border-border/50 h-14 text-lg">Log in</Button>
              </a>
              <a href="/login?mode=signup">
                <Button className="w-full bg-primary text-primary-foreground rounded-full font-black h-14 text-lg shadow-lg shadow-primary/20">Get Started</Button>
              </a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.nav>
  );
}
