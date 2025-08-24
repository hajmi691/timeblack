# Contributing to TimeBlock

نرحب بمساهماتكم في تطوير TimeBlock! هذا الدليل سيساعدكم على البدء.

## كيفية المساهمة

### 1. الإبلاغ عن المشاكل (Issues)

إذا وجدت مشكلة أو لديك اقتراح لتحسين:

1. تحقق من Issues الموجودة للتأكد من عدم وجود تقرير مماثل
2. أنشئ Issue جديد مع:
   - وصف واضح للمشكلة أو الاقتراح
   - خطوات إعادة إنتاج المشكلة (إن أمكن)
   - لقطات شاشة (إن أمكن)
   - معلومات البيئة (نظام التشغيل، إصدار Python، إلخ)

### 2. المساهمة بالكود

#### إعداد بيئة التطوير

```bash
# استنساخ المستودع
git clone https://github.com/your-username/timeblock.git
cd timeblock

# إنشاء بيئة افتراضية
python -m venv venv
source venv/bin/activate  # Linux/Mac
# أو
venv\Scripts\activate  # Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# إعداد البيانات الأولية
python init_data.py

# تشغيل الاختبارات
python run_tests.py
```

#### سير العمل

1. **Fork المستودع** على GitHub
2. **أنشئ فرع جديد** للميزة أو الإصلاح:
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **اكتب الكود** مع اتباع معايير الكود
4. **أضف اختبارات** للميزات الجديدة
5. **تأكد من نجاح جميع الاختبارات**:
   ```bash
   python run_tests.py
   ```
6. **Commit التغييرات**:
   ```bash
   git commit -m "Add amazing feature"
   ```
7. **Push إلى الفرع**:
   ```bash
   git push origin feature/amazing-feature
   ```
8. **أنشئ Pull Request**

### 3. معايير الكود

#### Python
- اتبع [PEP 8](https://pep8.org/) لتنسيق الكود
- استخدم أسماء متغيرات وصفية
- أضف docstrings للدوال والكلاسات
- حافظ على طول السطر أقل من 88 حرف

#### HTML/CSS
- استخدم Bootstrap classes عند الإمكان
- اتبع البنية الهرمية للعناصر
- أضف تعليقات للأقسام المعقدة

#### JavaScript
- استخدم ES6+ features
- اتبع camelCase للمتغيرات
- أضف تعليقات للدوال المعقدة

### 4. إرشادات الترجمة

#### إضافة نصوص جديدة
```python
# في ملفات Python
from flask_babel import gettext as _
message = _('Your message here')
```

```html
<!-- في ملفات HTML -->
{{ _('Your message here') }}
```

#### تحديث ملفات الترجمة
```bash
# استخراج النصوص الجديدة
pybabel extract -F babel.cfg -k _l -o messages.pot .

# تحديث الترجمات
pybabel update -i messages.pot -d app/translations
```

### 5. إرشادات الاختبارات

- اكتب اختبارات للميزات الجديدة
- تأكد من تغطية الحالات الحدية
- استخدم أسماء وصفية للاختبارات
- اتبع نمط Arrange-Act-Assert

```python
def test_add_task_success(self):
    """Test successful task creation."""
    # Arrange
    task_data = {'title': 'Test Task', 'priority': 'normal'}
    
    # Act
    response = self.client.post('/tasks/add', data=task_data)
    
    # Assert
    self.assertEqual(response.status_code, 302)
    task = Task.query.filter_by(title='Test Task').first()
    self.assertIsNotNone(task)
```

### 6. إرشادات التوثيق

- حدث README.md عند إضافة ميزات جديدة
- أضف أمثلة للاستخدام
- وثق التغييرات في CHANGELOG.md
- استخدم لغة واضحة ومفهومة

### 7. مراجعة الكود

سيتم مراجعة جميع Pull Requests من قبل المشرفين. نحن نبحث عن:

- **الوظائف**: هل الكود يعمل كما هو متوقع؟
- **الجودة**: هل الكود نظيف وقابل للقراءة؟
- **الاختبارات**: هل توجد اختبارات كافية؟
- **التوثيق**: هل التوثيق محدث؟
- **الأمان**: هل هناك مشاكل أمنية محتملة؟

### 8. أنواع المساهمات المرحب بها

- 🐛 **إصلاح الأخطاء**: إصلاح المشاكل الموجودة
- ✨ **ميزات جديدة**: إضافة وظائف جديدة
- 📚 **التوثيق**: تحسين أو إضافة توثيق
- 🎨 **التصميم**: تحسينات على واجهة المستخدم
- 🔧 **الأدوات**: تحسين أدوات التطوير
- 🌐 **الترجمة**: إضافة أو تحسين الترجمات
- ⚡ **الأداء**: تحسينات على الأداء
- 🧪 **الاختبارات**: إضافة أو تحسين الاختبارات

### 9. قواعد السلوك

- كن محترماً ومهذباً في جميع التفاعلات
- رحب بالمساهمين الجدد وساعدهم
- ركز على الكود وليس على الأشخاص
- تقبل النقد البناء بصدر رحب

### 10. الحصول على المساعدة

إذا كنت بحاجة إلى مساعدة:

- اطرح سؤالاً في Issues
- راجع التوثيق الموجود
- تحقق من الأمثلة في الكود

## شكراً لمساهمتكم! 🎉

كل مساهمة، مهما كانت صغيرة، تساعد في جعل TimeBlock أفضل للجميع.