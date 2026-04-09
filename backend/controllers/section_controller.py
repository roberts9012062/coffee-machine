import logging
from flask import Blueprint, request, jsonify
from app import db
from models.section import Section, SectionItem
from models.product import Product
from models.user import User
from flask_jwt_extended import jwt_required, get_jwt_identity

from datetime import datetime, timezone

section_bp = Blueprint('section', __name__)

logger = logging.getLogger(__name__)

@section_bp.route('/<string:code>', methods=['GET'])
def get_section(code):
    try:
        section = Section.query.filter_by(code=code, is_active=True).first()
        if not section:
            return jsonify({'message': 'Section not found or inactive'}), 404
            
        # Apply sorting and filtering
        query = SectionItem.query.filter_by(section_id=section.id, is_active=True)
        
        # Filter by time range
        now = datetime.now(timezone.utc)
        query = query.filter((SectionItem.start_time == None) | (SectionItem.start_time <= now))
        query = query.filter((SectionItem.end_time == None) | (SectionItem.end_time >= now))
        
        if section.sort_by == 'newest':
            query = query.order_by(SectionItem.created_at.desc())
        else:
            query = query.order_by(SectionItem.sort_order.asc())
            
        items = query.limit(section.display_limit).all()
        
        result = section.to_dict()
        result['items'] = [item.to_dict() for item in items]
        
        return jsonify({'section': result}), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

# Admin endpoints

@section_bp.route('', methods=['GET'])
@jwt_required()
def get_all_sections():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        sections = Section.query.all()
        return jsonify({'sections': [s.to_dict() for s in sections]}), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@section_bp.route('', methods=['POST'])
@jwt_required()
def create_section():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        data = request.get_json()
        new_section = Section(
            code=data.get('code'),
            title=data.get('title'),
            is_active=data.get('is_active', True),
            display_limit=data.get('display_limit', 8),
            sort_by=data.get('sort_by', 'sort_order'),
            template_type=data.get('template_type', 'grid')
        )
        db.session.add(new_section)
        db.session.commit()
        return jsonify({'message': 'Section created', 'section': new_section.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@section_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_section(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        section = Section.query.get_or_404(id)
        data = request.get_json()
        
        if 'title' in data: section.title = data['title']
        if 'is_active' in data: section.is_active = data['is_active']
        if 'display_limit' in data: section.display_limit = data['display_limit']
        if 'sort_by' in data: section.sort_by = data['sort_by']
        if 'template_type' in data: section.template_type = data['template_type']
        
        db.session.commit()
        return jsonify({'message': 'Section updated', 'section': section.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

# Section Items Management

@section_bp.route('/<int:section_id>/items', methods=['POST'])
@jwt_required()
def add_section_item(section_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        data = request.get_json()
        
        # Handle datetime parsing
        start_time = None
        end_time = None
        if data.get('start_time'):
            try:
                start_time = datetime.fromisoformat(data['start_time'].replace('Z', '+00:00'))
            except: pass
        if data.get('end_time'):
            try:
                end_time = datetime.fromisoformat(data['end_time'].replace('Z', '+00:00'))
            except: pass

        item = SectionItem(
            section_id=section_id,
            product_id=data.get('product_id'),
            title=data.get('title'),
            image_url=data.get('image_url'),
            link_url=data.get('link_url'),
            sort_order=data.get('sort_order', 0),
            is_active=data.get('is_active', True),
            start_time=start_time,
            end_time=end_time
        )
        db.session.add(item)
        db.session.commit()
        return jsonify({'message': 'Item added', 'item': item.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@section_bp.route('/items/<int:item_id>', methods=['PUT'])
@jwt_required()
def update_section_item(item_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        item = SectionItem.query.get_or_404(item_id)
        data = request.get_json()
        
        if 'title' in data: item.title = data['title']
        if 'image_url' in data: item.image_url = data['image_url']
        if 'link_url' in data: item.link_url = data['link_url']
        if 'sort_order' in data: item.sort_order = data['sort_order']
        if 'is_active' in data: item.is_active = data['is_active']
        
        if 'start_time' in data:
            if data['start_time']:
                try:
                    item.start_time = datetime.fromisoformat(data['start_time'].replace('Z', '+00:00'))
                except: pass
            else:
                item.start_time = None
                
        if 'end_time' in data:
            if data['end_time']:
                try:
                    item.end_time = datetime.fromisoformat(data['end_time'].replace('Z', '+00:00'))
                except: pass
            else:
                item.end_time = None
        
        db.session.commit()
        return jsonify({'message': 'Item updated', 'item': item.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@section_bp.route('/items/<int:item_id>', methods=['DELETE'])
@jwt_required()
def delete_section_item(item_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        item = SectionItem.query.get_or_404(item_id)
        db.session.delete(item)
        db.session.commit()
        return jsonify({'message': 'Item deleted'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500
