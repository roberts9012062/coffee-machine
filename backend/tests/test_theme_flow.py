import json

def test_create_default_theme(test_client, admin_token):
    payload = {
        "name": "默认主题",
        "description": "系统默认主题",
        "version": "1.0.0",
        "scope": "global",
        "is_default": True,
        "variables": {
            "--color-primary-main": "#2563eb"
        }
    }
    r = test_client.post('/api/themes/', json=payload, headers={'Authorization': f'Bearer {admin_token}'})
    assert r.status_code == 201
    data = r.get_json()
    assert data['is_default'] is True
    assert data['variables']['--color-primary-main'] == "#2563eb"

def test_update_version_and_rollback(test_client, admin_token):
    r = test_client.get('/api/themes/')
    theme_id = r.get_json()[0]['id']
    # update theme
    r2 = test_client.put(f'/api/themes/{theme_id}', json={
        "version": "1.0.1",
        "variables": {"--color-primary-main": "#1d4ed8"}
    }, headers={'Authorization': f'Bearer {admin_token}'})
    assert r2.status_code == 200
    # list versions
    r3 = test_client.get(f'/api/themes/{theme_id}/versions', headers={'Authorization': f'Bearer {admin_token}'})
    assert r3.status_code == 200
    versions = r3.get_json()
    assert len(versions) >= 1
    # rollback to first version
    version_id = versions[0]['id']
    r4 = test_client.post(f'/api/themes/{theme_id}/rollback/{version_id}', headers={'Authorization': f'Bearer {admin_token}'})
    assert r4.status_code == 200
    rolled = r4.get_json()
    assert rolled['version'] == versions[0]['version']

def test_publish_theme(test_client, admin_token):
    r = test_client.get('/api/themes/')
    theme_id = r.get_json()[0]['id']
    r2 = test_client.post(f'/api/themes/{theme_id}/publish', headers={'Authorization': f'Bearer {admin_token}'})
    assert r2.status_code == 200
    r3 = test_client.get('/api/themes/active')
    assert r3.status_code == 200
    active = r3.get_json()
    assert active['id'] == theme_id
