def test_get_all_users(test_client, admin_token):
    """测试获取所有用户（仅限管理员）"""
    response = test_client.get(
        '/api/users/users',
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    assert response.status_code == 200
    data = response.get_json()
    assert 'users' in data
    assert len(data['users']) >= 2  # 至少有管理员和普通用户


def test_get_all_users_unauthorized(test_client, user_token):
    """测试普通用户无权获取所有用户"""
    response = test_client.get(
        '/api/users/users',
        headers={'Authorization': f'Bearer {user_token}'}
    )
    assert response.status_code == 403


def test_create_user(test_client, admin_token):
    """测试创建用户"""
    response = test_client.post(
        '/api/users/register',
        json={
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'password'
        },
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    assert response.status_code == 201
    data = response.get_json()
    assert 'user' in data
    assert data['user']['username'] == 'newuser'


def test_update_user(test_client, admin_token):
    """测试更新用户"""
    # 先获取用户ID
    response = test_client.get(
        '/api/users/users',
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    user_id = response.get_json()['users'][1]['id']  # 获取普通用户ID
    
    # 更新用户
    response = test_client.put(
        f'/api/users/profile/{user_id}',
        json={
            'full_name': '更新后的用户名',
            'phone': '13800138000',
            'address': '更新后的地址'
        },
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    assert response.status_code == 200


def test_delete_user(test_client, admin_token):
    """测试删除用户"""
    # 先创建一个新用户
    response = test_client.post(
        '/api/users/register',
        json={
            'username': 'deleteuser',
            'email': 'delete@example.com',
            'password': 'password'
        },
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    user_id = response.get_json()['user']['id']
    
    # 删除用户
    response = test_client.delete(
        f'/api/users/{user_id}',
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    assert response.status_code == 200
    
    # 验证用户已删除
    response = test_client.get(
        '/api/users/users',
        headers={'Authorization': f'Bearer {admin_token}'}
    )
    users = response.get_json()['users']
    assert not any(user['id'] == user_id for user in users)
