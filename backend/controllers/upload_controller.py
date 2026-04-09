import logging
import os
import uuid
from flask import Blueprint, request, jsonify, send_from_directory, current_app
from flask_jwt_extended import jwt_required
from werkzeug.utils import secure_filename

upload_bp = Blueprint('upload', __name__)

logger = logging.getLogger(__name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@upload_bp.route('', methods=['POST'])
@jwt_required()
def upload_file():
    """上传文件"""
    if 'file' not in request.files:
        return jsonify({'message': '没有文件部分'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'message': '没有选择文件'}), 400
    
    if file and allowed_file(file.filename):
        # 生成安全的文件名
        filename = secure_filename(file.filename)
        # 生成唯一文件名，防止覆盖
        unique_filename = f"{uuid.uuid4().hex}_{filename}"
        
        # 确保上传目录存在
        upload_folder = os.path.join(current_app.root_path, '..', 'uploads')
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)
            
        # 保存文件
        file.save(os.path.join(upload_folder, unique_filename))
        
        # 返回文件URL
        # 注意：这里假设前端通过 /uploads/filename 访问文件
        # 需要在 create_app 中配置 static_folder 或路由来服务这些文件
        file_url = f"/uploads/{unique_filename}"
        
        return jsonify({
            'message': '上传成功',
            'url': file_url,
            'filename': unique_filename
        }), 201
        
    return jsonify({'message': '不支持的文件类型'}), 400

@upload_bp.route('/<path:filename>', methods=['GET'])
def serve_file(filename):
    """提供上传的文件访问"""
    upload_folder = os.path.join(current_app.root_path, '..', 'uploads')
    return send_from_directory(upload_folder, filename)
