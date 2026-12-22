import json

def main(p, c, m, query, session, request):
    excerpts = []
    for label, hits in [('政策条文', p), ('统计实绩', c), ('指标口径', m)]:
        for hit in (hits or [])[:2]:
            metadata = hit.get('metadata') or {}
            source = metadata.get('document_name') or hit.get('title') or ''
            excerpts.append(f'【{label} {source}】' + hit['content'][:750])
    payload = dict(query=query, session=session, request=request, evidence='\n'.join(excerpts))
    return {'result': json.dumps(payload, ensure_ascii=False)}