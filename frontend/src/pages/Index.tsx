import Navbar from "@/components/mathpix/Navbar";
import Hero from "@/components/mathpix/Hero";
import TrustedBy from "@/components/mathpix/TrustedBy";
import ForDevelopers from "@/components/mathpix/ForDevelopers";
import ForEnterprises from "@/components/mathpix/ForEnterprises";
import StatsBar from "@/components/mathpix/StatsBar";
import SnipProducts from "@/components/mathpix/SnipProducts";
import Testimonials from "@/components/mathpix/Testimonials";
import Features from "@/components/mathpix/Features";
import ExploreFeatures from "@/components/mathpix/ExploreFeatures";
import Pricing from "@/components/mathpix/Pricing";
import ContactSales from "@/components/mathpix/ContactSales";
import CTA from "@/components/mathpix/CTA";
import Footer from "@/components/mathpix/Footer";

const Index = () => {
  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <main>
        <Hero />
        <TrustedBy />
        <ForDevelopers />
        <ForEnterprises />
        <StatsBar />
        <SnipProducts />
        <Testimonials />
        <Features />
        <ExploreFeatures />
        <Pricing />
        <ContactSales />
        <CTA />
      </main>
      <Footer />
    </div>
  );
};

export default Index;
