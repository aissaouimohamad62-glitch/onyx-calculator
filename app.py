from flask import Flask, render_template

# إنشاء تطبيق الفلاسك
app = Flask(__name__)

# إعداد المسار الرئيسي للموقع
@app.route('/')
def home():
    # هذا السطر يخبر بايثون أن يفتح ملف index.html الموجود داخل مجلد templates
    return render_template('index.html')

# تشغيل التطبيق
if __name__ == '__main__':
    # البورت 5000 هو الافتراضي لتجارب VS Code
    app.run(debug=True)