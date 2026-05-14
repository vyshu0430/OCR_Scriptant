import snipMockup from "@/assets/snip-mockup.png";
import { Check } from "lucide-react";
import { Button } from "@/components/ui/button";

const features = [
  "Snip equations, text, tables from any source",
  "Export to LaTeX, Word, Markdown & more",
  "Solve and simplify with built-in computation",
  "Collaborate and share notes with teammates",
  "Works on macOS, Windows, iOS & Android",
];

export default function ForResearchers() {
  return (
    <section className="py-24 bg-background">
      <div className="max-w-7xl mx-auto px-6">
        <div className="grid lg:grid-cols-2 gap-16 items-center">
          {/* Text */}
          <div className="space-y-6">
            <p className="text-sm font-semibold text-primary uppercase tracking-widest">For Researchers</p>
            <h2 className="text-4xl font-extrabold text-foreground leading-tight">
              The World's Most Powerful Math OCR App
            </h2>
            <p className="text-muted-foreground text-lg leading-relaxed">
              Snip by Scriptant lets you capture and convert math expressions, equations, and text from any source — screenshots, PDFs, handwriting — in seconds.
            </p>
            <ul className="space-y-3">
              {features.map((f) => (
                <li key={f} className="flex items-start gap-3">
                  <div className="mt-0.5 w-5 h-5 rounded-full bg-primary/10 flex items-center justify-center flex-shrink-0">
                    <Check className="w-3 h-3 text-primary" />
                  </div>
                  <span className="text-sm text-muted-foreground">{f}</span>
                </li>
              ))}
            </ul>
            <div className="flex gap-3 pt-2">
              <Button className="bg-primary hover:bg-primary/90 text-primary-foreground font-semibold px-6 rounded-lg">
                Download Snip
              </Button>
              <Button variant="outline" className="border-primary text-primary hover:bg-blue-light font-semibold px-6 rounded-lg">
                Learn More
              </Button>
            </div>
          </div>

          {/* Image */}
          <div className="relative">
            <div className="absolute inset-0 bg-primary/5 rounded-2xl blur-3xl -z-10 scale-110" />
            <img
              src={snipMockup}
              alt="Snip app - math OCR"
              className="w-full rounded-2xl shadow-lg-custom border border-border"
            />
          </div>
        </div>
      </div>
    </section>
  );
}
