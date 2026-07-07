export type Project = {
  id: number; niche_name: string; description?: string; status: string; created_at: string;
  sources: Source[]; signal?: Signal; reports: Report[];
};
export type Source = { id: number; url: string; source_type: string; title?: string; raw_text?: string; relevance_score: number; extracted_data_json?: Record<string, unknown> };
export type Signal = { proven_demand: number; purchase_intent: number; social_media_potential: number; digital_product_fit: number; evergreen_potential: number; product_expansion: number; competition_gap: number; ease_of_entry: number; ai_advantage: number; confidence_score: number; explanation_json?: Record<string, unknown> };
export type Report = { id: number; opportunity_score: number; confidence_score: number; report_markdown: string; created_at: string };

const publicApi = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const serverApi = process.env.SERVER_API_URL || publicApi;

function baseUrl() {
  return typeof window === 'undefined' ? serverApi : publicApi;
}

export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${baseUrl()}${path}`, { ...init, cache: 'no-store', headers: { 'Content-Type': 'application/json', ...(init?.headers || {}) } });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}
export const latestReport = (p: Project) => [...p.reports].sort((a,b) => b.id - a.id)[0];
