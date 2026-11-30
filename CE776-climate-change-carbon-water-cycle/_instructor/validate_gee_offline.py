"""Offline validation of the CE776 Earth Engine notebooks.

Builds every Earth Engine object with the official algorithm signatures shipped
with earthengine-api 1.7.52 (no server execution), serializes each requested
object, checks visualization parameters, runs export cells with RUN_EXPORT=True,
and runs the client-side pandas/matplotlib code on structured fake results.

Usage (earthengine-api==1.7.52, pandas, matplotlib):
    python _instructor/validate_gee_offline.py week0[5-8]/*.ipynb
"""
import json, sys, types, glob, re, traceback
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import ee
from ee import apitestcase

ee.Reset()
ee.data._install_cloud_api_resource = lambda: None
ee.data.getAlgorithms = apitestcase.GetAlgorithms
ee.data.computeValue = lambda x: {'value': 'fake'}
ee.deprecation._FetchDataCatalogStac = lambda: {'links': []}
ee.Initialize(None, '', project='my-project')
ee.Authenticate = lambda *a, **k: None
ee.Initialize = lambda *a, **k: None

LOG = []


def fake_value(obj):
    s = obj.serialize(for_cloud_api=True)
    LOG.append(len(s))
    top = getattr(getattr(obj, 'func', None), '_signature', {}).get('name', '') if hasattr(obj, 'func') and obj.func else ''
    if 'AggregateFeatureCollection.array' in top or (top == '' and False):
        pass
    if top == 'AggregateFeatureCollection.array':
        j = json.loads(s)
        node = j['values'][j['result']]['functionInvocationValue']['arguments']['property']
        while 'valueReference' in node:
            node = j['values'][node['valueReference']]
        prop = node.get('constantValue')
        if prop == 'date':
            return ['2020-05-03', '2020-06-12', '2020-08-21']
        if prop == 'month':
            return list(range(1, 13))
        if prop == 'DATE_ACQUIRED':
            return ['2020-05-10', '2020-06-11']
        return [0.5, 0.6, 0.7] if prop == 'NDVI' else [float(i) for i in range(1, 13)] if prop == 'mm' else [10.0, 20.0]
    if top == 'AggregateFeatureCollection.histogram':
        return {'0': 60, '4': 60, '7': 60}
    if top == 'ConfusionMatrix.accuracy':
        return 0.83
    if top == 'ConfusionMatrix.array' or 'errorMatrix' in s and top in ('Collection.errorMatrix',):
        return [[1] * 11 for _ in range(11)]
    if isinstance(obj, ee.FeatureCollection) and 'reduceRegions' in s:
        return {'type': 'FeatureCollection', 'features': [
            {'properties': {'region': r, 'scale_m': sc, 'count': 100.0, 'mean': 50.0, 'stdDev': 10.0}}
            for r in ('southwest', 'north') for sc in (30, 300)]}
    if 'Reducer.group' in s and '"cluster"' in s:
        return {'groups': [{'cluster': k, 'mean': [0.05, 0.07, 0.06, 0.25, 0.15]} for k in range(4)]}
    if 'Reducer.group' in s and '"code"' in s:
        return {'groups': [{'code': c, 'sum': 100.0} for c in (10, 50, 80)]}
    if 'frequencyHistogram' in s:
        return {'10': 1000.0, '50': 2000.0, '80': 500.0}
    if top == 'Dictionary.get' and 'Classifier.explain' in s:
        return {b: 10.0 for b in ['B2', 'B3', 'B4', 'B8', 'B11']}
    return {'value': 1.0}


ee.ComputedObject.getInfo = lambda self: fake_value(self)
ee.batch.Task.start = lambda self: LOG.append('export-start')
ee.batch.Task.status = lambda self: {'state': 'READY (offline test)'}


class FakeMap:
    def centerObject(self, obj, zoom=None):
        obj.serialize()

    def addLayer(self, obj, vis=None, name=None, shown=True):
        vis = dict(vis or {})
        if isinstance(obj, ee.Image):
            img = obj
            if 'palette' in vis or 'min' in vis or 'bands' in vis:
                img = obj.visualize(**{k: v for k, v in vis.items()})
            img.serialize()
        else:
            obj.serialize()
        LOG.append(('layer', name))


geemap = types.ModuleType('geemap')
geemap.Map = FakeMap
sys.modules['geemap'] = geemap
plt.show = lambda *a, **k: None


def run(path):
    nb = json.load(open(path))
    g = {'__name__': '__main__'}
    tags_seen = []
    for i, c in enumerate(nb['cells']):
        if c['cell_type'] != 'code':
            continue
        src = ''.join(c['source'])
        tag = (c['metadata'].get('tags') or [''])[0]
        tags_seen.append(tag)
        if tag == 'setup-install':
            continue
        src = src.replace('PROJECT_ID = ""', 'PROJECT_ID = "offline-test"').replace('RUN_EXPORT = False', 'RUN_EXPORT = True')
        lines = src.split('\n')
        if lines[-1].strip() and not lines[-1].startswith((' ', '#')) and re.match(r'^[A-Za-z_][\w\.\[\]\'\(\), ]*$', lines[-1]) and '=' not in lines[-1]:
            lines[-1] = '_last = ' + lines[-1]
        try:
            exec(compile('\n'.join(lines), f'{path}#cell{i}', 'exec'), g)
        except Exception:
            print('FAIL', path, 'cell', i, tag)
            traceback.print_exc()
            return False
    return True


ok = True
for f in sys.argv[1:]:
    before = len(LOG)
    r = run(f)
    ok &= r
    print(('OK  ' if r else 'FAIL'), f.split('/')[-1], 'requests/layers/exports:', len(LOG) - before)
plt.close('all')
sys.exit(0 if ok else 1)
