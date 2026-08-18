import type { Metadata } from 'next';
import './globals.css';
import { ThemeProvider } from '../components/providers/ThemeProvider';
import { PopQuizProvider } from '../context/PopQuizContext';
import { Navbar } from '../components/Navbar';

export const metadata: Metadata = {
  title: 'Smitrace | Self-Sovereign Socratic Engine',
  description:
    'The Living Evidence Graph of Human Capability. Verifiable Socratic dialogue, 7 Evidence Vectors, and Stwo M31 Circle STARK cryptographic attestations.',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className="min-h-screen flex flex-col antialiased bg-background text-foreground selection:bg-accent/20 selection:text-accent">
        <ThemeProvider attribute="data-theme" defaultTheme="dark" enableSystem={false}>
          <PopQuizProvider>
            <Navbar />
            <main className="flex-1 w-full px-4 sm:px-6 lg:px-8 py-6 flex flex-col">
              {children}
            </main>
          </PopQuizProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
