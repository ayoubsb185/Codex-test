'use client';
import { useRouter } from 'next/navigation';
import { FormEvent, useState } from 'react';
import { api, Project } from '../../../lib/api';

export default function NewResearch() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true);
    const form = new FormData(event.currentTarget);
    const project = await api<Project>('/projects', { method: 'POST', body: JSON.stringify({ niche_name: form.get('niche_name'), description: form.get('description'), seed_keywords: form.get('seed_keywords') }) });
    router.push(`/projects/${project.id}`);
  }
  return <form onSubmit={submit} className="card mx-auto max-w-2xl space-y-5"><h1 className="text-3xl font-bold">New niche research</h1><label className="block space-y-2"><span>Niche name</span><input required name="niche_name" className="input" placeholder="ADHD planners" /></label><label className="block space-y-2"><span>Description</span><textarea name="description" className="input" placeholder="Optional positioning notes" /></label><label className="block space-y-2"><span>Seed keywords</span><input name="seed_keywords" className="input" placeholder="optional, comma separated" /></label><button disabled={loading} className="btn">{loading ? 'Creating…' : 'Create project'}</button></form>;
}
