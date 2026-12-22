
import json
def main(payload, gov, biz, home, report, summary):
    data = json.loads(payload)
    data.update(report=report,summary=summary,opinions={'政府':gov,'企业':biz,'居民':home})
    return {'result':json.dumps(data,ensure_ascii=False)}
