import React from 'react';
import Link from 'next/link';
import { ArrowLeft } from 'lucide-react';

export default function NotFound() {
  return (
    <div className="min-h-[60vh] flex flex-col items-center justify-center text-center px-4">
      <h2 className="text-3xl font-bold text-foreground mb-2">404 - Page Not Found</h2>
      <p className="text-foreground-secondary mb-6">The requested resource could not be found.</p>
      <Link
        href="/"
        className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-primary text-white hover:bg-primary-hover transition-colors text-sm font-medium"
      >
        <ArrowLeft className="w-4 h-4" /> Return Home
      </Link>
    </div>
  );
}
