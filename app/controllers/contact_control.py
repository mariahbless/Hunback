from flask import Blueprint, request, jsonify, current_app
from app.extension import db, mail
from app.models.contact import Contact
from flask_mail import Message

# Blueprint definition
contact_bp = Blueprint('contact', __name__, url_prefix='/api/v1/contact')

# Route to create a new contact
@contact_bp.route('/create', methods=['POST'])
def create_contact():
    data = request.json
    firstname = data.get('firstname')
    lastname = data.get('lastname')
    email = data.get('email')
    phone = data.get('contact')  # Avoid using variable name 'contact' here
    message_text = data.get('message')

    # Validate required fields
    if not all([firstname, lastname, email, phone, message_text]):
        return jsonify({'error': 'All fields are required!'}), 400

    try:
        # Save contact to DB
        new_contact = Contact(
            firstname=firstname,
            lastname=lastname,
            email=email,
            contact=phone,
            message=message_text
        )
        db.session.add(new_contact)
        db.session.commit()

        # Send thank-you email
        try:
            msg = Message(
                subject="Thank you for contacting Kenneth!",
                sender=current_app.config['MAIL_USERNAME'],
                recipients=[email]
            )
            msg.body = (
                f"Dear {firstname},\n\n"
                "Thank you for contacting kenneth — i am are excited to hear from you!\n\n"
                "👉 Take the next step — reply to this email with you area of interest to get started.\n\n"
                "Looking forward to keep in touch!\n\n"
                "Warm regards,\nKenneth olara"
            )
            mail.send(msg)
        except Exception as mail_err:
            print(f"Email sending failed: {mail_err}")

        # Return success response
        return jsonify({
            'message': f'{firstname}, you have successfully contacted kenneth',
            'data': {
                'firstname': firstname,
                'lastname': lastname,
                'email': email,
                'contact': phone,
                'message': message_text
            }
        }), 200

    except Exception as db_err:
        db.session.rollback()
        return jsonify({'error': str(db_err)}), 500
