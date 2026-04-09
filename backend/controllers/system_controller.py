import logging
from flask import Blueprint, request, jsonify
from models.system_config import SystemConfig
from models.email_template import EmailTemplate
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User
from utils.crypto import encrypt_value, decrypt_value
from utils.email_sender import send_email

system_bp = Blueprint('system', __name__)

logger = logging.getLogger(__name__)

def check_admin():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or not user.is_admin:
        return False
    return True

@system_bp.route('/email-config', methods=['GET'])
@jwt_required()
def get_email_config():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    configs = SystemConfig.query.filter(SystemConfig.key.like('smtp_%')).all()
    config_dict = {c.key: c.value for c in configs}
    
    # Don't return actual password, just a placeholder or empty
    if 'smtp_password' in config_dict and config_dict['smtp_password']:
        config_dict['smtp_password'] = '********'
        
    return jsonify(config_dict), 200

@system_bp.route('/email-config', methods=['PUT'])
@jwt_required()
def update_email_config():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    data = request.get_json()
    allowed_keys = ['smtp_host', 'smtp_port', 'smtp_user', 'smtp_password', 'smtp_from_name']
    
    for key in allowed_keys:
        if key in data:
            config = SystemConfig.query.filter_by(key=key).first()
            value = data[key]
            
            # Encrypt password
            if key == 'smtp_password':
                if value == '********': # Don't update if it's the placeholder
                    continue
                value = encrypt_value(value)
                is_encrypted = True
            else:
                is_encrypted = False
                
            if config:
                config.value = value
                config.is_encrypted = is_encrypted
            else:
                config = SystemConfig(key=key, value=value, is_encrypted=is_encrypted)
                db.session.add(config)
    
    try:
        db.session.commit()
        return jsonify({'message': '配置更新成功'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('更新失败: %s', e)
        return jsonify({'message': '更新失败'}), 500

@system_bp.route('/email-templates', methods=['GET'])
@jwt_required()
def get_email_templates():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    templates = EmailTemplate.query.all()
    return jsonify([t.to_dict() for t in templates]), 200

@system_bp.route('/email-templates', methods=['POST'])
@jwt_required()
def create_email_template():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    data = request.get_json()
    required_fields = ['template_key', 'name', 'subject', 'body_html']
    for field in required_fields:
        if field not in data or not data[field]:
             return jsonify({'message': f'缺少必填字段: {field}'}), 400
             
    # Check duplicate key
    if EmailTemplate.query.filter_by(template_key=data['template_key']).first():
        return jsonify({'message': '模板Key已存在'}), 400
        
    template = EmailTemplate(
        template_key=data['template_key'],
        name=data['name'],
        subject=data['subject'],
        body_html=data['body_html'],
        body_text=data.get('body_text', '')
    )
    
    try:
        db.session.add(template)
        db.session.commit()
        return jsonify({'message': '模板创建成功', 'template': template.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('创建失败: %s', e)
        return jsonify({'message': '创建失败'}), 500

@system_bp.route('/email-templates/<int:id>', methods=['PUT'])
@jwt_required()
def update_email_template(id):
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    template = EmailTemplate.query.get(id)
    if not template:
        return jsonify({'message': '模板不存在'}), 404
        
    data = request.get_json()
    if 'subject' in data:
        template.subject = data['subject']
    if 'body_html' in data:
        template.body_html = data['body_html']
    if 'body_text' in data:
        template.body_text = data['body_text']
        
    try:
        db.session.commit()
        return jsonify({'message': '模板更新成功', 'template': template.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('更新失败: %s', e)
        return jsonify({'message': '更新失败'}), 500

@system_bp.route('/email-test', methods=['POST'])
@jwt_required()
def test_email():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
        
    data = request.get_json()
    email = data.get('email')
    if not email:
        return jsonify({'message': '缺少收件人邮箱'}), 400
        
    success, msg = send_email(email, "测试邮件 / Test Email", 
                            "<p>这是一封来自咖啡机商城的测试邮件。</p><p>This is a test email from Coffee Machine Store.</p>", 
                            "这是一封来自咖啡机商城的测试邮件。")
    if success:
        return jsonify({'message': '测试邮件发送成功'}), 200
    else:
        # 如果是配置问题，返回 400；如果是发送错误，返回 500
        status_code = 400 if "未配置" in msg else 500
        return jsonify({'message': f'发送失败: {msg}'}), status_code

@system_bp.route('/website-config', methods=['GET'])
@jwt_required()
def get_website_config():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    keys = [
        'site_name', 'site_description', 'site_keywords', 
        'site_logo', 'site_favicon', 'site_copyright', 'site_icp',
        'seo_title', 'default_share_image',
        'contact_phone', 'contact_email', 'contact_address', 
        'contact_hours', 'contact_other'
    ]
    
    configs = SystemConfig.query.filter(SystemConfig.key.in_(keys)).all()
    config_dict = {c.key: c.value for c in configs}
    
    # Fill missing keys with empty strings or defaults
    for key in keys:
        if key not in config_dict:
            config_dict[key] = ''
            
    return jsonify(config_dict), 200

@system_bp.route('/website-config', methods=['PUT'])
@jwt_required()
def update_website_config():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    data = request.get_json()
    allowed_keys = [
        'site_name', 'site_description', 'site_keywords', 
        'site_logo', 'site_favicon', 'site_copyright', 'site_icp',
        'seo_title', 'default_share_image',
        'contact_phone', 'contact_email', 'contact_address', 
        'contact_hours', 'contact_other'
    ]
    
    for key in allowed_keys:
        if key in data:
            config = SystemConfig.query.filter_by(key=key).first()
            value = data[key]
            
            if config:
                config.value = value
            else:
                config = SystemConfig(key=key, value=value)
                db.session.add(config)
    
    try:
        db.session.commit()
        return jsonify({'message': '网站配置更新成功'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('更新失败: %s', e)
        return jsonify({'message': '更新失败'}), 500

@system_bp.route('/public-config', methods=['GET'])
def get_public_config():
    keys = [
        'site_name', 'site_description', 'site_keywords', 
        'site_logo', 'site_favicon', 'site_copyright', 'site_icp',
        'seo_title', 'default_share_image',
        'contact_phone', 'contact_email', 'contact_address', 
        'contact_hours', 'contact_other'
    ]
    
    configs = SystemConfig.query.filter(SystemConfig.key.in_(keys)).all()
    config_dict = {c.key: c.value for c in configs}
    
    return jsonify(config_dict), 200
