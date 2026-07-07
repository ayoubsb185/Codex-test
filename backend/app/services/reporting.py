from app.services.scoring import calculate_opportunity


def generate_report(project, sources, signal) -> str:
    opportunity = calculate_opportunity(signal)
    top_sources = sorted(sources, key=lambda s: s.relevance_score or 0, reverse=True)[:10]
    evidence = "\n".join(f"- [{s.title or s.url}]({s.url}) — {s.source_type}, relevance {s.relevance_score}" for s in top_sources)
    examples = "\n".join(f"- {s.title or 'Untitled'}: {(s.extracted_data_json or {}).get('price') or 'price not found'}" for s in sources if s.source_type in {"marketplace", "competitor"}) or "- No clear competitor products found yet."
    return f"""# Market Intelligence Report: {project.niche_name}

## Executive summary
{project.niche_name} receives an Opportunity Score of **{opportunity}/100** with **{signal.confidence_score}/100** confidence. This is an opportunity score, not a popularity score: it balances demand evidence, buyer intent, social content potential, digital product fit, competitive gaps, and ease of entry.

## Evidence found
{evidence or '- No sources collected yet.'}

## Competitor/product examples
{examples}

## Audience pain points
- Look for repeated questions, overwhelm, planning friction, and requests for simpler templates in community and review sources.
- Prioritize pains that can be solved with planners, checklists, guides, workbooks, or templates.

## Product ideas
- Beginner-friendly planner bundle
- Printable checklist pack
- Short implementation guide
- Workbook with prompts and examples
- Template library with simple customization notes

## Content opportunities
- Faceless short-form tutorials
- Before/after organization examples
- Common mistakes and quick wins
- Product walkthroughs using source-backed pain points

## Risks
- High marketplace saturation can reduce discoverability.
- Extraction may miss JavaScript-heavy evidence until Playwright is added.
- Validate source claims manually before making launch decisions.

## Score breakdown
- Proven demand: {signal.proven_demand}/100
- Purchase intent: {signal.purchase_intent}/100
- Social media potential: {signal.social_media_potential}/100
- Digital product fit: {signal.digital_product_fit}/100
- Evergreen potential: {signal.evergreen_potential}/100
- Product expansion: {signal.product_expansion}/100
- Competition gap: {signal.competition_gap}/100
- Ease of entry: {signal.ease_of_entry}/100
- AI advantage: {signal.ai_advantage}/100

## Confidence level
Confidence is based on source count, source diversity, usable extracted text, and evidence strength. Current confidence: **{signal.confidence_score}/100**.

## Final recommendation
{"Proceed with a small validation product and content test." if opportunity >= 70 else "Research deeper or narrow the niche before building." if opportunity >= 50 else "Avoid or reposition unless new buyer evidence is found."}
"""
