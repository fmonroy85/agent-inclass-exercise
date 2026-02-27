import importlib.util
import os
import sys


def load_app_module():
    # Load the app module by file path so tests run regardless of package name
    here = os.path.dirname(__file__)
    proj_root = os.path.abspath(os.path.join(here, '..'))
    
    # Ensure project root is in sys.path so imports like 'from store import Store' work
    if proj_root not in sys.path:
        sys.path.insert(0, proj_root)
    
    app_path = os.path.join(proj_root, 'app.py')
    spec = importlib.util.spec_from_file_location('qi_app', app_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_get_rate():
    mod = load_app_module()
    client = mod.app.test_client()
    resp = client.get('/rate')
    assert resp.status_code == 200
    text = resp.get_data(as_text=True)
    assert 'name="visit_date"' in text
    assert 'name="nurse"' in text
    assert 'name="physician"' in text


def test_post_rate_valid():
    mod = load_app_module()
    mod.store.clear()
    client = mod.app.test_client()
    resp = client.post('/rate', data={'visit_date': '2025-01-01', 'nurse': '4', 'physician': '5'}, follow_redirects=True)
    assert resp.status_code in (200, 302)
    subs = mod.store.list_submissions()
    assert len(subs) == 1
    assert subs[0]['date'] == '2025-01-01'


def test_dashboard_shows_chart_data():
    mod = load_app_module()
    mod.store.clear()
    client = mod.app.test_client()
    client.post('/rate', data={'visit_date': '2025-01-01', 'nurse': '4', 'physician': '5'}, follow_redirects=True)
    client.post('/rate', data={'visit_date': '2025-01-02', 'nurse': '2', 'physician': '3'}, follow_redirects=True)
    resp = client.get('/dashboard')
    assert resp.status_code == 200
    text = resp.get_data(as_text=True)
    assert '<canvas' in text
    assert '2025-01-01' in text
