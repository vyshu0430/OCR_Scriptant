import { useEffect } from "react";
import { Toaster } from "@/components/ui/toaster";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { TooltipProvider } from "@/components/ui/tooltip";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { BrowserRouter, Routes, Route, useLocation } from "react-router-dom";
import Index from "./pages/Index";
import NotFound from "./pages/NotFound";
import SnipPage from "./pages/products/SnipPage";
import SnippingToolPage from "./pages/products/SnippingToolPage";
import ChromeExtensionPage from "./pages/products/ChromeExtensionPage";
import ConvertAPIPage from "./pages/products/ConvertAPIPage";
import SecureConversionPage from "./pages/products/SecureConversionPage";
import GenericContentPage from "./pages/GenericContentPage";

const queryClient = new QueryClient();

/**
 * Component to force a server-side reload for legacy/backend routes
 */
const ServerRoute = () => {
  const location = useLocation();
  useEffect(() => {
    // Force a full page reload from the server for these specific paths
    window.location.href = window.location.pathname + window.location.search;
  }, [location]);
  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center">
      <div className="flex flex-col items-center gap-4">
        <div className="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
        <p className="text-slate-400 font-bold animate-pulse uppercase tracking-[0.2em] text-xs">Redirecting to Secure Server...</p>
      </div>
    </div>
  );
};

const App = () => (
  <QueryClientProvider client={queryClient}>
    <TooltipProvider>
      <Toaster />
      <Sonner />
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Index />} />
          
          {/* Force server-side handling for these routes */}
          <Route path="/login" element={<ServerRoute />} />
          <Route path="/app" element={<ServerRoute />} />
          <Route path="/pricing" element={<ServerRoute />} />

          {/* Product Pages */}
          <Route path="/products/snip" element={<SnipPage />} />
          <Route path="/products/snipping-tool" element={<SnippingToolPage />} />
          <Route path="/products/chrome-extension" element={<ChromeExtensionPage />} />
          <Route path="/products/convert-api" element={<ConvertAPIPage />} />
          <Route path="/products/secure-conversion" element={<SecureConversionPage />} />
          
          {/* Dynamic Content Pages */}
          <Route path="/use-cases/:id" element={<GenericContentPage />} />
          <Route path="/features/:id" element={<GenericContentPage />} />
          
          {/* Catch-all route */}
          <Route path="*" element={<NotFound />} />
        </Routes>
      </BrowserRouter>
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;
