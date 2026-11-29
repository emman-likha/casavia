import type { Metadata } from "next";
import { GoogleAnalytics } from "@next/third-parties/google";
import { Fraunces, Inter } from "next/font/google";

import { siteUrl } from "@/lib/siteUrl/siteUrl";

import "./globals.css";

const ga4MeasurementId = process.env.NEXT_PUBLIC_GA4_MEASUREMENT_ID;

// Fonts from the Casavia design brief: an editorial serif for headings, a clean sans for text.
const fraunces = Fraunces({ variable: "--font-fraunces", subsets: ["latin"] });
const inter = Inter({ variable: "--font-inter", subsets: ["latin"] });

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl()),
  title: { default: "Casavia", template: "%s | Casavia" },
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={`${fraunces.variable} ${inter.variable} h-full antialiased`}>
      <body className="flex min-h-full flex-col">
        <main className="flex-1">{children}</main>
      </body>
      {ga4MeasurementId ? <GoogleAnalytics gaId={ga4MeasurementId} /> : null}
    </html>
  );
}
