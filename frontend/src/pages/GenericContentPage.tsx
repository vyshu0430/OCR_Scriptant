import { useParams } from "react-router-dom";
import PageTemplate from "@/components/PageTemplate";
import { BookOpen, FlaskConical, Users, Code, Brain, GraduationCap, PenTool, Edit3, FileText, Image as ImageIcon, FileCheck, Table2, Search, FileSymlink, Sparkles, CheckCircle2, ShieldCheck, Zap } from "lucide-react";

const pageData: Record<string, any> = {
  // --- USE CASES ---
  "accessibility": {
    badge: "Accessibility", badgeIcon: BookOpen, badgeColor: "bg-teal-100 text-teal-700", accentColor: "text-teal-600",
    bgGradient: "bg-gradient-to-br from-teal-50 to-white", buttonColor: "bg-teal-600", buttonHover: "hover:bg-teal-700",
    ctaBg: "bg-teal-600", ctaTextColor: "text-teal-100", ctaBtnColor: "bg-white text-teal-700 hover:bg-teal-50",
    heading: "Make Documents", headingAccent: "Universally Accessible.", subheading: "Automatically convert PDFs and images into screen-reader friendly MathML and structured HTML.",
    primaryCta: "Start Converting", secondaryCta: "Read Guide",
    featuresTitle: "Accessibility First", featuresSubtitle: "Meet ADA and WCAG compliance effortlessly.",
    iconBg: "bg-teal-50", iconBgHover: "group-hover:bg-teal-600", iconColor: "text-teal-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-teal-100",
    features: [
      { icon: BookOpen, title: "MathML Generation", desc: "Convert visual equations into semantic MathML for screen readers." },
      { icon: FileCheck, title: "Alt-Text Automation", desc: "Automatically generate descriptive text for complex charts and diagrams." }
    ],
    ctaTitle: "Ready to improve accessibility?", ctaSubtitle: "Join universities worldwide making education accessible to everyone.", ctaButton: "Try it Free"
  },
  "chemistry": {
    badge: "Chemistry", badgeIcon: FlaskConical, badgeColor: "bg-rose-100 text-rose-700", accentColor: "text-rose-600",
    bgGradient: "bg-gradient-to-br from-rose-50 to-white", buttonColor: "bg-rose-600", buttonHover: "hover:bg-rose-700",
    ctaBg: "bg-rose-600", ctaTextColor: "text-rose-100", ctaBtnColor: "bg-white text-rose-700 hover:bg-rose-50",
    heading: "Process Chemical", headingAccent: "Documents at Scale.", subheading: "Digitize chemical structures, reaction diagrams, and spectroscopic data with high precision.",
    primaryCta: "Try Chemistry OCR", secondaryCta: "View Examples",
    featuresTitle: "Built for Chemists", featuresSubtitle: "Extract SMILES and InChI directly from PDFs.",
    iconBg: "bg-rose-50", iconBgHover: "group-hover:bg-rose-600", iconColor: "text-rose-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-rose-100",
    features: [
      { icon: FlaskConical, title: "Structure Recognition", desc: "Convert 2D molecule images into SMILES or molfile formats." },
      { icon: Search, title: "Literature Mining", desc: "Quickly index and search through thousands of chemistry research papers." }
    ],
    ctaTitle: "Digitize your lab notebooks today.", ctaSubtitle: "The fastest way to convert visual chemistry into computable data.", ctaButton: "Get Started"
  },
  "collaboration": {
    badge: "Collaboration", badgeIcon: Users, badgeColor: "bg-blue-100 text-blue-700", accentColor: "text-blue-600",
    bgGradient: "bg-gradient-to-br from-blue-50 to-white", buttonColor: "bg-blue-600", buttonHover: "hover:bg-blue-700",
    ctaBg: "bg-blue-600", ctaTextColor: "text-blue-100", ctaBtnColor: "bg-white text-blue-700 hover:bg-blue-50",
    heading: "Collaborate on", headingAccent: "STEM Documents.", subheading: "Share, edit, and co-author complex scientific documents in real-time.",
    primaryCta: "Invite Team", secondaryCta: "Learn More",
    featuresTitle: "Seamless Teamwork", featuresSubtitle: "Stop emailing PDFs back and forth.",
    iconBg: "bg-blue-50", iconBgHover: "group-hover:bg-blue-600", iconColor: "text-blue-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-blue-100",
    features: [
      { icon: Users, title: "Real-time Editing", desc: "Work together on Markdown and LaTeX documents simultaneously." },
      { icon: Edit3, title: "Version Control", desc: "Track changes, revert to previous versions, and manage document history." }
    ],
    ctaTitle: "Work better, together.", ctaSubtitle: "Bring your research team onto a unified platform.", ctaButton: "Create Workspace"
  },
  "developer": {
    badge: "Developers", badgeIcon: Code, badgeColor: "bg-slate-100 text-slate-700", accentColor: "text-slate-800",
    bgGradient: "bg-gradient-to-br from-slate-100 to-white", buttonColor: "bg-slate-800", buttonHover: "hover:bg-slate-900",
    ctaBg: "bg-slate-900", ctaTextColor: "text-slate-300", ctaBtnColor: "bg-white text-slate-900 hover:bg-slate-100",
    heading: "Build Powerful", headingAccent: "Data Pipelines.", subheading: "Integrate our OCR and document extraction engines directly into your applications.",
    primaryCta: "Get API Keys", secondaryCta: "Read Docs",
    featuresTitle: "Developer First", featuresSubtitle: "Robust APIs, SDKs, and comprehensive documentation.",
    iconBg: "bg-slate-200", iconBgHover: "group-hover:bg-slate-800", iconColor: "text-slate-700", iconColorHover: "group-hover:text-white", borderHover: "hover:border-slate-300",
    features: [
      { icon: Code, title: "RESTful API", desc: "Simple, fast, and scalable endpoints for all extraction needs." },
      { icon: Zap, title: "Webhooks", desc: "Get real-time notifications when batch processing is complete." }
    ],
    ctaTitle: "Start building today.", ctaSubtitle: "Generous free tier for developers.", ctaButton: "Sign Up Free"
  },
  "llm": {
    badge: "AI/ML", badgeIcon: Brain, badgeColor: "bg-violet-100 text-violet-700", accentColor: "text-violet-600",
    bgGradient: "bg-gradient-to-br from-violet-50 to-white", buttonColor: "bg-violet-600", buttonHover: "hover:bg-violet-700",
    ctaBg: "bg-violet-900", ctaTextColor: "text-violet-200", ctaBtnColor: "bg-white text-violet-900 hover:bg-violet-50",
    heading: "Train Better", headingAccent: "Language Models.", subheading: "Feed your LLMs with clean, structured Markdown extracted from messy PDFs.",
    primaryCta: "Process Dataset", secondaryCta: "View Case Studies",
    featuresTitle: "LLM-Ready Data", featuresSubtitle: "Garbage in, garbage out. We ensure high-quality input.",
    iconBg: "bg-violet-50", iconBgHover: "group-hover:bg-violet-600", iconColor: "text-violet-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-violet-100",
    features: [
      { icon: FileText, title: "Structured Markdown", desc: "Perfect format for fine-tuning or RAG pipelines." },
      { icon: Table2, title: "Table Parsing", desc: "Convert complex tables into clean Markdown or CSV." }
    ],
    ctaTitle: "Fuel your next AI model.", ctaSubtitle: "Process millions of pages with our enterprise batch API.", ctaButton: "Contact Sales"
  },
  "research": {
    badge: "Academia", badgeIcon: GraduationCap, badgeColor: "bg-amber-100 text-amber-700", accentColor: "text-amber-600",
    bgGradient: "bg-gradient-to-br from-amber-50 to-white", buttonColor: "bg-amber-600", buttonHover: "hover:bg-amber-700",
    ctaBg: "bg-amber-600", ctaTextColor: "text-amber-100", ctaBtnColor: "bg-white text-amber-700 hover:bg-amber-50",
    heading: "Accelerate", headingAccent: "Academic Research.", subheading: "Digitize literature, extract data points, and manage citations effortlessly.",
    primaryCta: "Get Edu Discount", secondaryCta: "Learn More",
    featuresTitle: "Focus on Discovery", featuresSubtitle: "Spend less time formatting and more time researching.",
    iconBg: "bg-amber-50", iconBgHover: "group-hover:bg-amber-600", iconColor: "text-amber-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-amber-100",
    features: [
      { icon: Search, title: "Literature Review", desc: "Quickly extract key findings and methodologies from papers." },
      { icon: FileSymlink, title: "Export to LaTeX", desc: "Instantly convert references and equations for your manuscript." }
    ],
    ctaTitle: "Special pricing for students and faculty.", ctaSubtitle: "Verify your academic email to get 50% off.", ctaButton: "Apply Now"
  },

  // --- FEATURES ---
  "handwriting": {
    badge: "Feature", badgeIcon: PenTool, badgeColor: "bg-indigo-100 text-indigo-700", accentColor: "text-indigo-600",
    bgGradient: "bg-gradient-to-br from-indigo-50 to-white", buttonColor: "bg-indigo-600", buttonHover: "hover:bg-indigo-700",
    ctaBg: "bg-indigo-900", ctaTextColor: "text-indigo-200", ctaBtnColor: "bg-white text-indigo-900 hover:bg-indigo-50",
    heading: "Handwriting", headingAccent: "Recognition.", subheading: "State-of-the-art HTR (Handwritten Text Recognition) for math, notes, and forms.",
    primaryCta: "Try Handwriting OCR", secondaryCta: "Read Docs",
    featuresTitle: "Read the Unreadable", featuresSubtitle: "Our neural networks are trained on millions of handwritten samples.",
    iconBg: "bg-indigo-50", iconBgHover: "group-hover:bg-indigo-600", iconColor: "text-indigo-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-indigo-100",
    features: [
      { icon: PenTool, title: "Cursive & Print", desc: "Accurately transcribes both cursive and block lettering." },
      { icon: Sparkles, title: "Handwritten Math", desc: "Converts messy handwritten equations directly to pristine LaTeX." }
    ],
    ctaTitle: "Turn your notes into text.", ctaSubtitle: "Upload a photo of your notebook to see it in action.", ctaButton: "Try it out"
  },
  "digital-ink": {
    badge: "Feature", badgeIcon: Edit3, badgeColor: "bg-cyan-100 text-cyan-700", accentColor: "text-cyan-600",
    bgGradient: "bg-gradient-to-br from-cyan-50 to-white", buttonColor: "bg-cyan-600", buttonHover: "hover:bg-cyan-700",
    ctaBg: "bg-cyan-800", ctaTextColor: "text-cyan-100", ctaBtnColor: "bg-white text-cyan-800 hover:bg-cyan-50",
    heading: "Digital Ink", headingAccent: "Processing.", subheading: "Perfect for tablet users. Convert your stylus strokes into searchable text.",
    primaryCta: "Get the App", secondaryCta: "Watch Demo",
    featuresTitle: "Tablet Ready", featuresSubtitle: "Seamlessly integrates with iPad and Android tablets.",
    iconBg: "bg-cyan-50", iconBgHover: "group-hover:bg-cyan-600", iconColor: "text-cyan-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-cyan-100",
    features: [
      { icon: Edit3, title: "Stroke Analysis", desc: "Uses stroke timing and direction for higher accuracy than static image OCR." },
      { icon: Zap, title: "Real-time Conversion", desc: "Watch your writing turn into text as you draw." }
    ],
    ctaTitle: "Upgrade your note-taking.", ctaSubtitle: "Available on all major tablet platforms.", ctaButton: "Download App"
  },
  "markdown": {
    badge: "Feature", badgeIcon: FileText, badgeColor: "bg-gray-100 text-gray-700", accentColor: "text-gray-800",
    bgGradient: "bg-gradient-to-br from-gray-100 to-white", buttonColor: "bg-gray-800", buttonHover: "hover:bg-gray-900",
    ctaBg: "bg-gray-900", ctaTextColor: "text-gray-300", ctaBtnColor: "bg-white text-gray-900 hover:bg-gray-100",
    heading: "Scriptant", headingAccent: "Markdown.", subheading: "An extended Markdown flavor specifically designed for scientific publishing.",
    primaryCta: "Read the Spec", secondaryCta: "Try Editor",
    featuresTitle: "Beyond Standard Markdown", featuresSubtitle: "First-class support for math, chemistry, and complex layouts.",
    iconBg: "bg-gray-200", iconBgHover: "group-hover:bg-gray-800", iconColor: "text-gray-700", iconColorHover: "group-hover:text-white", borderHover: "hover:border-gray-300",
    features: [
      { icon: Code, title: "Native LaTeX Embeds", desc: "Mix Markdown and LaTeX seamlessly in the same document." },
      { icon: Table2, title: "Advanced Tables", desc: "Support for multi-row, multi-column, and grid tables." }
    ],
    ctaTitle: "Write science faster.", ctaSubtitle: "The simplest way to author complex documents.", ctaButton: "Start Writing"
  },
  "image-conversion": {
    badge: "Feature", badgeIcon: ImageIcon, badgeColor: "bg-fuchsia-100 text-fuchsia-700", accentColor: "text-fuchsia-600",
    bgGradient: "bg-gradient-to-br from-fuchsia-50 to-white", buttonColor: "bg-fuchsia-600", buttonHover: "hover:bg-fuchsia-700",
    ctaBg: "bg-fuchsia-800", ctaTextColor: "text-fuchsia-100", ctaBtnColor: "bg-white text-fuchsia-800 hover:bg-fuchsia-50",
    heading: "Image to", headingAccent: "Text Conversion.", subheading: "Extract text, math, and tables from any image format (PNG, JPG, HEIC).",
    primaryCta: "Upload Image", secondaryCta: "See Formats",
    featuresTitle: "Any Image, Any Content", featuresSubtitle: "High-fidelity extraction regardless of image quality.",
    iconBg: "bg-fuchsia-50", iconBgHover: "group-hover:bg-fuchsia-600", iconColor: "text-fuchsia-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-fuchsia-100",
    features: [
      { icon: Sparkles, title: "Image Enhancement", desc: "Auto-deskew, binarization, and contrast adjustment applied before OCR." },
      { icon: ImageIcon, title: "Format Independence", desc: "Drop in a photo from your phone or a screenshot from your PC." }
    ],
    ctaTitle: "Have an image you need converted?", ctaSubtitle: "Try our web app right now.", ctaButton: "Open Web App"
  },
  "pdf-conversion": {
    badge: "Feature", badgeIcon: FileSymlink, badgeColor: "bg-red-100 text-red-700", accentColor: "text-red-600",
    bgGradient: "bg-gradient-to-br from-red-50 to-white", buttonColor: "bg-red-600", buttonHover: "hover:bg-red-700",
    ctaBg: "bg-red-800", ctaTextColor: "text-red-100", ctaBtnColor: "bg-white text-red-800 hover:bg-red-50",
    heading: "Full PDF", headingAccent: "Conversion.", subheading: "Convert entire multi-page PDFs into structured Markdown, Word, or HTML.",
    primaryCta: "Convert PDF", secondaryCta: "View API",
    featuresTitle: "Preserve the Structure", featuresSubtitle: "We don't just extract text; we reconstruct the document.",
    iconBg: "bg-red-50", iconBgHover: "group-hover:bg-red-600", iconColor: "text-red-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-red-100",
    features: [
      { icon: FileCheck, title: "Layout Analysis", desc: "Detects columns, headers, footers, and reading order automatically." },
      { icon: Table2, title: "Figure Extraction", desc: "Crops out charts and images and embeds them in the final output." }
    ],
    ctaTitle: "Stop copy-pasting from PDFs.", ctaSubtitle: "Get your data out in seconds.", ctaButton: "Try PDF Converter"
  },
  "table-ocr": {
    badge: "Feature", badgeIcon: Table2, badgeColor: "bg-emerald-100 text-emerald-700", accentColor: "text-emerald-600",
    bgGradient: "bg-gradient-to-br from-emerald-50 to-white", buttonColor: "bg-emerald-600", buttonHover: "hover:bg-emerald-700",
    ctaBg: "bg-emerald-800", ctaTextColor: "text-emerald-100", ctaBtnColor: "bg-white text-emerald-800 hover:bg-emerald-50",
    heading: "Advanced", headingAccent: "Table OCR.", subheading: "Extract complex data tables into CSV, Excel, or Markdown grids.",
    primaryCta: "Extract Table", secondaryCta: "Read Guide",
    featuresTitle: "Tame Tabular Data", featuresSubtitle: "Even borderless or deeply merged tables are processed accurately.",
    iconBg: "bg-emerald-50", iconBgHover: "group-hover:bg-emerald-600", iconColor: "text-emerald-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-emerald-100",
    features: [
      { icon: Table2, title: "Merged Cell Support", desc: "Understands spanning rows and columns." },
      { icon: Zap, title: "Borderless Tables", desc: "Detects implicit grid structures even without visible lines." }
    ],
    ctaTitle: "Need data from a table?", ctaSubtitle: "Upload a screenshot and get a CSV instantly.", ctaButton: "Extract Now"
  },
  "pdf-search": {
    badge: "Feature", badgeIcon: Search, badgeColor: "bg-yellow-100 text-yellow-700", accentColor: "text-yellow-600",
    bgGradient: "bg-gradient-to-br from-yellow-50 to-white", buttonColor: "bg-yellow-600", buttonHover: "hover:bg-yellow-700",
    ctaBg: "bg-yellow-800", ctaTextColor: "text-yellow-100", ctaBtnColor: "bg-white text-yellow-800 hover:bg-yellow-50",
    heading: "Semantic", headingAccent: "PDF Search.", subheading: "Find equations, concepts, and text inside unsearchable scanned documents.",
    primaryCta: "Search Documents", secondaryCta: "Learn More",
    featuresTitle: "Beyond Keyword Matching", featuresSubtitle: "Search by mathematical equivalence or semantic meaning.",
    iconBg: "bg-yellow-50", iconBgHover: "group-hover:bg-yellow-600", iconColor: "text-yellow-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-yellow-100",
    features: [
      { icon: Brain, title: "Math Search", desc: "Search for `E=mc^2` and find it even if it's written as `m = E/c^2`." },
      { icon: Search, title: "Full-Text Indexing", desc: "Automatically OCRs and indexes every document you upload." }
    ],
    ctaTitle: "Never lose a formula again.", ctaSubtitle: "Organize and search your entire reference library.", ctaButton: "Try Search"
  },
  "pdf-reader": {
    badge: "Feature", badgeIcon: BookOpen, badgeColor: "bg-sky-100 text-sky-700", accentColor: "text-sky-600",
    bgGradient: "bg-gradient-to-br from-sky-50 to-white", buttonColor: "bg-sky-600", buttonHover: "hover:bg-sky-700",
    ctaBg: "bg-sky-800", ctaTextColor: "text-sky-100", ctaBtnColor: "bg-white text-sky-800 hover:bg-sky-50",
    heading: "Intelligent", headingAccent: "PDF Reader.", subheading: "Read, annotate, and instantly extract content without leaving the viewer.",
    primaryCta: "Open Reader", secondaryCta: "Download App",
    featuresTitle: "The Ultimate Reading Experience", featuresSubtitle: "Designed specifically for scientific literature.",
    iconBg: "bg-sky-50", iconBgHover: "group-hover:bg-sky-600", iconColor: "text-sky-600", iconColorHover: "group-hover:text-white", borderHover: "hover:border-sky-100",
    features: [
      { icon: BookOpen, title: "Reflow Mode", desc: "Read multi-column PDFs comfortably on mobile devices." },
      { icon: Edit3, title: "Smart Annotations", desc: "Highlight an equation and instantly get its LaTeX representation." }
    ],
    ctaTitle: "Upgrade your reading workflow.", ctaSubtitle: "Available on web, desktop, and mobile.", ctaButton: "Launch Reader"
  }
};

export default function GenericContentPage() {
  const { id } = useParams();
  const data = pageData[id as string];

  if (!data) {
    return (
      <div className="min-h-screen bg-white flex flex-col">
        <Navbar />
        <div className="flex-1 flex items-center justify-center pt-24 text-center">
            <div>
                <h1 className="text-4xl font-black text-gray-900 mb-4">Content Not Found</h1>
                <p className="text-gray-500 mb-8">The page you're looking for doesn't exist or is still being built.</p>
                <a href="/" className="text-blue-600 font-bold hover:underline">Return Home</a>
            </div>
        </div>
        <Footer />
      </div>
    );
  }

  return <PageTemplate {...data} />;
}
