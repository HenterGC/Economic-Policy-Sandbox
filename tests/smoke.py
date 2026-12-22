"""Run the Dify code nodes and storage API in isolation, without a model."""
import json, os, secrets, sys, sqlite3, tempfile, runpy
from pathlib import Path
from contextlib import closing
from fastapi.testclient import TestClient
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
def node(prefix):
    return runpy.run_path(str(next((root/'workflow/nodes').glob(prefix+'*.py'))))['main']
with tempfile.TemporaryDirectory() as state:
    os.environ.update(POLICY_DATA=state, POLICY_KEY=secrets.token_hex(32))
    from backend import server
    with TestClient(server.app) as c:
        c.headers.update({'X-Policy':os.environ['POLICY_KEY']})
        payload=node('合并')([{'content':'模拟条件，无真实政策含义。'}],[],[],'假设商品100元补贴10%', 'demo','r1')['result']
        form=json.loads(node('准备')(payload,'预算','库存','家庭支出','测试报告','测试摘要')['result'])
        assert c.post('/run',json=form,headers={'X-Policy':'wrong'}).status_code==403
        assert c.post('/run',json=dict(form,summary='')).status_code==422
        response=c.post('/run',json=form)
        assert response.status_code==200
        assert 'SIM-001' in node('提取')(response.text)['result']
        assert response.json() == c.post('/run',json=form).json()
        assert 'SIM-001' in c.post('/context',json={'session':'demo'}).text
        assert 'SIM-' not in c.post('/context',json={'session':'other'}).text
        with closing(sqlite3.connect(server.db)) as db:
            assert db.execute('select count(*) from simulation_runs').fetchone()[0]==1
            assert db.execute('select count(*) from economic_baseline').fetchone()[0]==9
        print('PASS: workflow functions, authentication, validation, archive, replay, session filtering')
