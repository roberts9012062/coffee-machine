#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
快速链接功能完整性验证脚本
检查前后端快速链接功能是否正常工作
"""
import requests
import json
import sys
import io

# 设置标准输出编码为UTF-8
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE_URL = 'http://127.0.0.1:5000/api'

def print_section(title):
    print('\n' + '=' * 70)
    print(f'  {title}')
    print('=' * 70)

def test_public_api():
    """测试公开快速链接API"""
    print_section('1. 测试公开快速链接API')
    
    try:
        response = requests.get(f'{BASE_URL}/quick-links')
        print(f'✓ 状态码: {response.status_code}')
        
        if response.status_code == 200:
            data = response.json()
            print(f'✓ 返回数据类型: {type(data).__name__}')
            print(f'✓ 快速链接数量: {len(data)}')
            
            if len(data) > 0:
                print('\n快速链接列表:')
                for link in data:
                    print(f'  - {link["title"]} ({link["url"]}) - 激活: {link["is_active"]}')
                return True
            else:
                print('❌ 警告: 返回数据为空')
                return False
        else:
            print(f'❌ 请求失败: {response.text}')
            return False
    except Exception as e:
        print(f'❌ 错误: {str(e)}')
        return False

def test_admin_api():
    """测试管理员快速链接API"""
    print_section('2. 测试管理员快速链接API')
    
    try:
        # 登录获取token
        login_response = requests.post(
            f'{BASE_URL}/users/admin/login',
            json={'username': 'admin', 'password': 'admin'}
        )
        
        if login_response.status_code != 200:
            print(f'❌ 登录失败: {login_response.text}')
            return False
        
        token = login_response.json().get('access_token')
        print(f'✓ 登录成功')
        
        # 测试管理员接口
        headers = {'Authorization': f'Bearer {token}'}
        
        # 测试不带分页参数
        print('\n测试不带分页参数:')
        response1 = requests.get(f'{BASE_URL}/quick-links/admin', headers=headers)
        print(f'  状态码: {response1.status_code}')
        if response1.status_code == 200:
            data1 = response1.json()
            print(f'  ✓ 返回字段: {list(data1.keys())}')
            print(f'  ✓ 快速链接数量: {len(data1.get("quick_links", []))}')
        
        # 测试带分页参数
        print('\n测试带分页参数:')
        params = {'page': 1, 'per_page': 10}
        response2 = requests.get(f'{BASE_URL}/quick-links/admin', headers=headers, params=params)
        print(f'  状态码: {response2.status_code}')
        if response2.status_code == 200:
            data2 = response2.json()
            print(f'  ✓ 返回字段: {list(data2.keys())}')
            print(f'  ✓ 当前页: {data2.get("current_page")}')
            print(f'  ✓ 每页数量: {data2.get("per_page")}')
            print(f'  ✓ 总数: {data2.get("total")}')
            print(f'  ✓ 总页数: {data2.get("pages")}')
            
            if 'quick_links' in data2 and len(data2['quick_links']) > 0:
                print('\n  快速链接列表:')
                for link in data2['quick_links']:
                    print(f'    [{link["id"]}] {link["title"]} - 排序: {link["sort_order"]}')
                return True
        
        return False
    except Exception as e:
        print(f'❌ 错误: {str(e)}')
        return False

def test_crud_operations():
    """测试增删改查操作"""
    print_section('3. 测试CRUD操作')
    
    try:
        # 登录
        login_response = requests.post(
            f'{BASE_URL}/users/admin/login',
            json={'username': 'admin', 'password': 'admin'}
        )
        token = login_response.json().get('access_token')
        headers = {'Authorization': f'Bearer {token}'}
        
        # 创建
        print('\n测试创建:')
        new_link = {
            'title': '测试链接',
            'url': '/test',
            'icon': 'test-icon',
            'sort_order': 999,
            'is_active': True,
            'requires_auth': False
        }
        create_response = requests.post(f'{BASE_URL}/quick-links', json=new_link, headers=headers)
        print(f'  创建响应状态码: {create_response.status_code}')
        print(f'  创建响应内容: {create_response.json()}')
        
        if create_response.status_code == 201:
            response_data = create_response.json()
            created_link = response_data.get('link', response_data)
            test_id = created_link.get('id')
            
            if not test_id:
                print(f'  ❌ 创建响应结构异常: {response_data}')
                return False
                
            print(f'  ✓ 创建成功: ID={test_id}')
            
            # 更新
            print('\n测试更新:')
            update_data = {'title': '测试链接(已更新)', 'is_active': False}
            update_response = requests.put(
                f'{BASE_URL}/quick-links/{test_id}',
                json=update_data,
                headers=headers
            )
            if update_response.status_code == 200:
                print(f'  ✓ 更新成功')
            else:
                print(f'  ❌ 更新失败: {update_response.json()}')
            
            # 删除
            print('\n测试删除:')
            delete_response = requests.delete(f'{BASE_URL}/quick-links/{test_id}', headers=headers)
            if delete_response.status_code == 200:
                print(f'  ✓ 删除成功')
                return True
            else:
                print(f'  ❌ 删除失败: {delete_response.json()}')
        else:
            print(f'  ❌ 创建失败')
        
        return False
    except Exception as e:
        import traceback
        print(f'❌ 错误: {str(e)}')
        print(f'错误详情: {traceback.format_exc()}')
        return False

def main():
    print('\n')
    print('*' * 70)
    print('*' + ' ' * 68 + '*')
    print('*' + '快速链接功能完整性验证'.center(66) + '*')
    print('*' + ' ' * 68 + '*')
    print('*' * 70)
    
    results = []
    
    # 测试公开API
    results.append(('公开API', test_public_api()))
    
    # 测试管理员API
    results.append(('管理员API', test_admin_api()))
    
    # 测试CRUD操作
    results.append(('CRUD操作', test_crud_operations()))
    
    # 输出总结
    print_section('测试结果汇总')
    all_passed = True
    for name, passed in results:
        status = '✓ 通过' if passed else '✗ 失败'
        print(f'{name}: {status}')
        if not passed:
            all_passed = False
    
    print('\n' + '=' * 70)
    if all_passed:
        print('✓ 所有测试通过！快速链接功能正常工作。')
    else:
        print('✗ 部分测试失败，请检查日志。')
    print('=' * 70 + '\n')
    
    return all_passed

if __name__ == '__main__':
    main()

