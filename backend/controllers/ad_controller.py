import logging
from flask import Blueprint, request, jsonify
from app import db
from models.ad import Ad
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User
from datetime import datetime, timezone

ad_bp = Blueprint('ad', __name__)

logger = logging.getLogger(__name__)

@ad_bp.route('/public', methods=['GET'])
def get_public_ads():
    try:
        now = datetime.now(timezone.utc)
        # Filter active ads
        query = Ad.query.filter_by(is_active=True)
        
        ads = query.order_by(Ad.sort_order).all()
        
        valid_ads = []
        for ad in ads:
            # Check time range
            if ad.start_time and ad.start_time > now:
                continue
            if ad.end_time and ad.end_time < now:
                continue
            valid_ads.append(ad.to_dict())
            
        return jsonify({'ads': valid_ads}), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@ad_bp.route('', methods=['GET'])
@jwt_required()
def get_all_ads():
    """管理员获取所有广告（支持分页、搜索和筛选）"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
        
        # 分页参数
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        # 搜索和筛选参数
        search = request.args.get('search')
        is_active_param = request.args.get('is_active')
        
        # 构建查询
        query = Ad.query
        
        # 搜索功能
        if search:
            query = query.filter(Ad.title.ilike(f'%{search}%') | Ad.link_url.ilike(f'%{search}%'))
        
        # 状态筛选
        if is_active_param:
             is_active = is_active_param.lower() == 'true'
             query = query.filter_by(is_active=is_active)
        
        # 排序：按sort_order升序
        query = query.order_by(Ad.sort_order)
        
        # 执行分页查询
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'ads': [ad.to_dict() for ad in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': pagination.page,
            'per_page': per_page
        }), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@ad_bp.route('', methods=['POST'])
@jwt_required()
def create_ad():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        data = request.get_json()
        
        start_time = None
        if data.get('start_time'):
            try:
                # Handle ISO format with potential Z
                start_time = datetime.fromisoformat(data.get('start_time').replace('Z', '+00:00'))
            except:
                pass
                
        end_time = None
        if data.get('end_time'):
            try:
                end_time = datetime.fromisoformat(data.get('end_time').replace('Z', '+00:00'))
            except:
                pass

        new_ad = Ad(
            title=data.get('title'),
            image_url=data.get('image_url'),
            link_url=data.get('link_url'),
            sort_order=data.get('sort_order', 0),
            is_active=data.get('is_active', True),
            start_time=start_time,
            end_time=end_time
        )
        
        db.session.add(new_ad)
        db.session.commit()
        return jsonify({'message': 'Ad created successfully', 'ad': new_ad.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@ad_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_ad(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        ad = Ad.query.get_or_404(id)
        data = request.get_json()
        
        ad.title = data.get('title', ad.title)
        ad.image_url = data.get('image_url', ad.image_url)
        ad.link_url = data.get('link_url', ad.link_url)
        ad.sort_order = data.get('sort_order', ad.sort_order)
        ad.is_active = data.get('is_active', ad.is_active)
        
        if 'start_time' in data:
            if data['start_time']:
                try:
                    ad.start_time = datetime.fromisoformat(data['start_time'].replace('Z', '+00:00'))
                except:
                    pass
            else:
                ad.start_time = None
                
        if 'end_time' in data:
            if data['end_time']:
                try:
                    ad.end_time = datetime.fromisoformat(data['end_time'].replace('Z', '+00:00'))
                except:
                    pass
            else:
                ad.end_time = None
        
        db.session.commit()
        return jsonify({'message': 'Ad updated successfully', 'ad': ad.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@ad_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_ad(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        ad = Ad.query.get_or_404(id)
        db.session.delete(ad)
        db.session.commit()
        return jsonify({'message': 'Ad deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500
