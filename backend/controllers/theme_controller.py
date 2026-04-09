import logging
from flask import Blueprint, request, jsonify, send_file, Response
from app import db
from models.theme import Theme
from models.theme_version import ThemeVersion
from models.operation_log import OperationLog
from flask_jwt_extended import jwt_required, get_jwt_identity
import json
from datetime import datetime
import io
import queue

theme_bp = Blueprint('theme', __name__)

logger = logging.getLogger(__name__)

subscribers = []
MAX_SUBSCRIBERS = 100

def publish_event(event_type, payload):
    message = json.dumps({'type': event_type, 'data': payload})
    for q in list(subscribers):
        try:
            q.put(message, block=False)
        except Exception:
            try:
                subscribers.remove(q)
            except ValueError:
                pass

@theme_bp.route('/', methods=['GET'])
def get_themes():
    """获取主题列表（支持分页和搜索）"""
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 搜索参数
    search = request.args.get('search')
    
    # 构建查询
    query = Theme.query
    
    # 搜索功能
    if search:
        query = query.filter(Theme.name.ilike(f'%{search}%') | Theme.description.ilike(f'%{search}%'))
    
    # 排序：按创建时间倒序
    query = query.order_by(Theme.created_at.desc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'themes': [theme.to_dict() for theme in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page,
        'per_page': per_page
    }), 200

@theme_bp.route('/', methods=['POST'])
@jwt_required()
def create_theme():
    data = request.get_json()
    
    if Theme.query.filter_by(name=data.get('name')).first():
        return jsonify({'message': 'Theme name already exists'}), 400
    
    theme = Theme(
        name=data.get('name'),
        description=data.get('description'),
        variables=json.dumps(data.get('variables', {})),
        scope=data.get('scope', 'global'),
        version=data.get('version', '1.0.0'),
        is_default=bool(data.get('is_default', False))
    )
    
    db.session.add(theme)
    db.session.commit()
    
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='create',
        resource_type='theme',
        resource_id=theme.id,
        details=json.dumps(theme.to_dict())
    ))
    db.session.commit()
    
    publish_event('theme_created', theme.to_dict())
    
    return jsonify(theme.to_dict()), 201

@theme_bp.route('/<int:id>', methods=['GET'])
def get_theme(id):
    theme = Theme.query.get_or_404(id)
    return jsonify(theme.to_dict()), 200

@theme_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_theme(id):
    theme = Theme.query.get_or_404(id)
    data = request.get_json()
    
    if 'name' in data and data['name'] != theme.name:
        if Theme.query.filter_by(name=data['name']).first():
            return jsonify({'message': 'Theme name already exists'}), 400
        theme.name = data['name']
        
    if 'description' in data:
        theme.description = data['description']
        
    if 'variables' in data:
        # Snapshot before update
        snapshot = ThemeVersion(
            theme_id=theme.id,
            name=theme.name,
            description=theme.description,
            variables=theme.variables,
            scope=theme.scope,
            version=theme.version
        )
        db.session.add(snapshot)
        theme.variables = json.dumps(data['variables'])
        
    if 'scope' in data:
        theme.scope = data['scope']
        
    if 'version' in data:
        theme.version = data['version']
    
    if 'is_default' in data:
        theme.is_default = bool(data['is_default'])
        if theme.is_default:
            Theme.query.filter(Theme.id != theme.id).update({Theme.is_default: False})
        
    db.session.commit()
    
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='update',
        resource_type='theme',
        resource_id=theme.id,
        details=json.dumps(data)
    ))
    db.session.commit()
    
    publish_event('theme_updated', theme.to_dict())
    return jsonify(theme.to_dict()), 200

@theme_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_theme(id):
    theme = Theme.query.get_or_404(id)
    
    # 检查是否是默认风格
    if theme.is_default:
        return jsonify({'message': '不能删除默认风格'}), 400
    
    # 检查是否是激活风格
    if theme.is_active:
        return jsonify({'message': 'Cannot delete active theme'}), 400
        
    db.session.delete(theme)
    db.session.commit()
    
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='delete',
        resource_type='theme',
        resource_id=id,
        details=json.dumps({'name': theme.name})
    ))
    db.session.commit()
    
    publish_event('theme_deleted', {'id': id})
    return jsonify({'message': 'Theme deleted successfully'}), 200

@theme_bp.route('/<int:id>/activate', methods=['POST'])
@jwt_required()
def activate_theme(id):
    theme = Theme.query.get_or_404(id)
    
    # Deactivate all other themes
    Theme.query.update({Theme.is_active: False})
    
    # Activate this theme
    theme.is_active = True
    db.session.commit()
    
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='activate',
        resource_type='theme',
        resource_id=theme.id,
        details=json.dumps({'name': theme.name})
    ))
    db.session.commit()
    
    publish_event('theme_activated', theme.to_dict())
    return jsonify(theme.to_dict()), 200

@theme_bp.route('/active', methods=['GET'])
def get_active_theme():
    theme = Theme.query.filter_by(is_active=True).first()
    if not theme:
        # Return a default empty theme or 404
        return jsonify({'message': 'No active theme found'}), 404
    return jsonify(theme.to_dict()), 200

@theme_bp.route('/export/<int:id>', methods=['GET'])
@jwt_required()
def export_theme(id):
    theme = Theme.query.get_or_404(id)
    data = theme.to_dict()
    
    # Create a JSON file in memory
    mem = io.BytesIO()
    mem.write(json.dumps(data, indent=2).encode('utf-8'))
    mem.seek(0)
    
    return send_file(
        mem,
        mimetype='application/json',
        as_attachment=True,
        download_name=f"{theme.name}_v{theme.version}.json"
    )

@theme_bp.route('/import', methods=['POST'])
@jwt_required()
def import_theme():
    if 'file' not in request.files:
        return jsonify({'message': 'No file part'}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({'message': 'No selected file'}), 400
        
    if file:
        # 限制文件大小（1MB）
        file.seek(0, 2)
        size = file.tell()
        file.seek(0)
        if size > 1024 * 1024:
            return jsonify({'message': '文件大小不能超过1MB'}), 400

        try:
            content = json.load(file)
            
            # Check for existing name
            base_name = content.get('name', 'Imported Theme')
            name = base_name
            counter = 1
            while Theme.query.filter_by(name=name).first():
                name = f"{base_name} ({counter})"
                counter += 1
            
            theme = Theme(
                name=name,
                description=content.get('description', ''),
                variables=json.dumps(content.get('variables', {})),
                version=content.get('version', '1.0.0'),
                is_active=False 
            )
            
            db.session.add(theme)
            db.session.commit()
            
            db.session.add(OperationLog(
                user_id=int(get_jwt_identity()),
                action='import',
                resource_type='theme',
                resource_id=theme.id,
                details=json.dumps({'name': theme.name})
            ))
            db.session.commit()
            
            publish_event('theme_imported', theme.to_dict())
            return jsonify(theme.to_dict()), 201
        except Exception as e:
            return jsonify({'message': '文件格式无效，请上传有效的JSON主题文件'}), 400

@theme_bp.route('/<int:id>/publish', methods=['POST'])
@jwt_required()
def publish_theme(id):
    theme = Theme.query.get_or_404(id)
    Theme.query.update({Theme.is_active: False})
    theme.is_active = True
    db.session.commit()
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='publish',
        resource_type='theme',
        resource_id=theme.id,
        details=json.dumps({'name': theme.name})
    ))
    db.session.commit()
    publish_event('theme_published', theme.to_dict())
    return jsonify({'message': 'published', 'theme': theme.to_dict()}), 200

@theme_bp.route('/<int:id>/set-default', methods=['POST'])
@jwt_required()
def set_default(id):
    theme = Theme.query.get_or_404(id)
    Theme.query.update({Theme.is_default: False})
    theme.is_default = True
    db.session.commit()
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='set_default',
        resource_type='theme',
        resource_id=theme.id,
        details=json.dumps({'name': theme.name})
    ))
    db.session.commit()
    return jsonify(theme.to_dict()), 200

@theme_bp.route('/<int:id>/versions', methods=['GET'])
@jwt_required()
def list_versions(id):
    Theme.query.get_or_404(id)
    versions = ThemeVersion.query.filter_by(theme_id=id).order_by(ThemeVersion.created_at.desc()).all()
    return jsonify([v.to_dict() for v in versions]), 200

@theme_bp.route('/<int:id>/rollback/<int:version_id>', methods=['POST'])
@jwt_required()
def rollback(id, version_id):
    theme = Theme.query.get_or_404(id)
    version = ThemeVersion.query.filter_by(id=version_id, theme_id=id).first()
    if not version:
        return jsonify({'message': 'Version not found'}), 404
    theme.variables = version.variables
    theme.version = version.version
    db.session.commit()
    db.session.add(OperationLog(
        user_id=int(get_jwt_identity()),
        action='rollback',
        resource_type='theme',
        resource_id=theme.id,
        details=json.dumps({'version_id': version_id})
    ))
    db.session.commit()
    publish_event('theme_rolled_back', theme.to_dict())
    return jsonify(theme.to_dict()), 200

@theme_bp.route('/events', methods=['GET'])
def theme_events():
    if len(subscribers) >= MAX_SUBSCRIBERS:
        return jsonify({'message': 'Too many SSE connections'}), 503
    q = queue.SimpleQueue()
    subscribers.append(q)
    def stream():
        try:
            while True:
                data = q.get()
                yield f"data: {data}\n\n"
        except GeneratorExit:
            try:
                subscribers.remove(q)
            except ValueError:
                pass
    return Response(stream(), mimetype='text/event-stream')
