import "./globals.css";

export const metadata = {
  title: "Sant Gadge Baba University FAQ Chatbot",
  description:
    "AI-powered helpdesk for admissions, courses, fees, exams, hostel, library, and placements. Built with Next.js, Flask, NLTK, TF-IDF and cosine similarity.",
};

export const viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#050817",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin="anonymous"
        />
        <link
          href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
          rel="stylesheet"
        />
      </head>
      <body>{children}</body>
    </html>
  );
}
