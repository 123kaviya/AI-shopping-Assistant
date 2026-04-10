import "./globals.css";
import type { Metadata } from "next";

import { Inter } from "next/font/google";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });

export const metadata: Metadata = {
  title: "ShopAI — AI-Powered Shopping Assistant",
  description: "Find the best products with AI-powered real-time recommendations, comparisons, and deals.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={inter.variable}>
      <body className="font-sans">
        <script
          dangerouslySetInnerHTML={{
            __html: `
              (function () {
                try {
                  var raw = localStorage.getItem("shopai_user_profile");
                  var theme = "dark";
                  if (raw) {
                    var parsed = JSON.parse(raw);
                    if (parsed && parsed.theme === "light") {
                      theme = "light";
                    }
                  }
                  document.documentElement.classList.toggle("dark-theme", theme === "dark");
                } catch (e) {
                  document.documentElement.classList.add("dark-theme");
                }
              })();
            `,
          }}
        />
        {children}
      </body>
    </html>
  );
}
