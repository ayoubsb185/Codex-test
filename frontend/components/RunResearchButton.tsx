'use client';
import { useRouter } from 'next/navigation';
import { useState } from 'react';
import { api } from '../lib/api';
export default function RunResearchButton({ id }: { id: number }) {
  const router = useRouter(); const [loading, setLoading] = useState(false);
  return <button className="btn" disabled={loading} onClick={async () => { setLoading(true); await api(`/projects/${id}/run-full-research`, { method: 'POST' }); router.refresh(); setLoading(false); }}>{loading ? 'Researching…' : 'Run full research'}</button>;
}
