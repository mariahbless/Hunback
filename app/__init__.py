from flask import Flask
from app.extension import db, migrate
from app.controllers.contact_control import contact_bp
from flask_mail import Mail
from flask_cors import CORS   # ✅ added
import os
from dotenv import load_dotenv

# create mail instance here
mail = Mail()

# application factory function
def create_app():
    load_dotenv()
    
    # app instance
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Mail config
    app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER')        # smtp.gmail.com
    app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))  # 587
    app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS') == 'True'
    app.config['MAIL_USE_SSL'] = False                          # must be False when using TLS
    app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')    # your email
    app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')    # app password
    app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)

    # ✅ Enable CORS so React (localhost:3000) can access Flask
    CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})

    # Import models so migrations can detect them
    from app.models.contact import Contact  

    # Register blueprints (with versioned prefix for API)
    app.register_blueprint(contact_bp, url_prefix="/api/v1/contact")

    @app.route("/")
    def home():
        return "Kenneth's portfolio project"
    
    return app


# from flask import Flask
# from app.extension import db, migrate
# from app.controllers.contact_control import contact_bp
# from flask_mail import Mail
# import os
# from dotenv import load_dotenv

# # create mail instance here
# mail = Mail()

# # application factory function
# def create_app():
#     load_dotenv()
    
#     # app instance
#     app = Flask(__name__)
#     app.config.from_object('config.Config')

#     # Mail config
#     app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER')        # smtp.gmail.com
#     app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587)) # 587
#     app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS') == 'True'
#     app.config['MAIL_USE_SSL'] = False                          # must be False when using TLS
#     app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')    # your email
#     app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')    # app password
#     app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')


#     # Init extensions
#     db.init_app(app)
#     migrate.init_app(app, db)
#     mail.init_app(app)   # ✅ now works because we defined mail above

#     # Import models so migrations can detect them
#     from app.models.contact import Contact  

#     # Register blueprints
#     app.register_blueprint(contact_bp)

#     @app.route("/")
#     def home():
#         return "Difa-ug Recess project"
    
#     return app


# # from flask import Flask
# # from app.extension import db,migrate
# # from app.controllers.contact_control import contact
# # from flask_mail import Mail
# # import os
# # from dotenv import load_dotenv

# # #application factory function
# # def create_app():
# #     load_dotenv()
    
# #     #app instance
# #     app = Flask(__name__)
# #     app.config.from_object('config.Config')


# #     app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER')
# #     app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
# #     app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS') == 'True'
# #     app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
# #     app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')

    
# #     db.init_app(app)
# #     migrate.init_app(app,db)
# #     mail.init_app(app)
  
    

# #     #Calling models to the init fil
# #     from app.models.contact import Contact
   



    
# #     app.register_blueprint(contact)



# #     @app.route("/")
# #     def home():
# #         return "Difa-ug Recess project"
    
  
    
# #     return app

