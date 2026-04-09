from app import create_app, db
from models.email_template import EmailTemplate

app = create_app()

def init_email_templates():
    with app.app_context():
        # 1. 注册验证码模板
        t1 = EmailTemplate.query.filter_by(template_key='register_verification').first()
        if not t1:
            t1 = EmailTemplate(
                template_key='register_verification',
                name='注册验证码',
                subject='【Coffee Store】注册验证码 / Registration Code',
                body_html='''
<div style="font-family: Arial, sans-serif; padding: 20px; color: #333;">
    <h2 style="color: #4A90E2;">欢迎注册 / Welcome</h2>
    <p>您好 / Hello,</p>
    <p>您的注册验证码是：</p>
    <div style="background-color: #f5f5f5; padding: 15px; font-size: 24px; font-weight: bold; letter-spacing: 5px; text-align: center; margin: 20px 0;">
        ${verification_code}
    </div>
    <p>该验证码在5分钟内有效。如果是您本人操作，请尽快完成注册。</p>
    <p>Valid for 5 minutes. If this was you, please complete registration.</p>
    <hr style="border: none; border-top: 1px solid #eee; margin: 30px 0;">
    <p style="font-size: 12px; color: #999;">此邮件由系统自动发送，请勿回复。<br>Auto-generated email, please do not reply.</p>
</div>
                ''',
                body_text='您的注册验证码是: ${verification_code}。有效期5分钟。'
            )
            db.session.add(t1)
            print("Added 'register_verification' template.")

        # 2. 订单确认模板
        t2 = EmailTemplate.query.filter_by(template_key='order_confirmation').first()
        if not t2:
            t2 = EmailTemplate(
                template_key='order_confirmation',
                name='订单确认',
                subject='【Coffee Store】订单确认 / Order Confirmation',
                body_html='''
<div style="font-family: Arial, sans-serif; padding: 20px; color: #333;">
    <h2 style="color: #27AE60;">订单已确认 / Order Confirmed</h2>
    <p>您好 / Hello,</p>
    <p>感谢您的购买！您的订单 <b>${order_id}</b> 已收到。</p>
    <p>订单总额: <b>¥${total_amount}</b></p>
    <p>我们将尽快为您发货。</p>
    <hr style="border: none; border-top: 1px solid #eee; margin: 30px 0;">
    <p style="font-size: 12px; color: #999;">此邮件由系统自动发送，请勿回复。</p>
</div>
                ''',
                body_text='感谢您的购买！您的订单 ${order_id} 已收到。总额: ¥${total_amount}。'
            )
            db.session.add(t2)
            print("Added 'order_confirmation' template.")

        try:
            db.session.commit()
            print("Email templates initialized successfully.")
        except Exception as e:
            db.session.rollback()
            print(f"Error initializing templates: {e}")

if __name__ == '__main__':
    init_email_templates()
