import './globals.css';
import Link from 'next/link';
export const metadata = { title: 'Market Intelligence Engine' };
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en"><body><main className="mx-auto max-w-7xl p-6"><nav className="mb-8 flex items-center justify-between"><Link href="/" className="text-xl font-bold">Market Intel Engine</Link><div className="flex gap-4 text-sm"><Link href="/projects/new">New Research</Link><Link href="/compare">Compare</Link></div></nav>{children}</main></body></html>;
}
