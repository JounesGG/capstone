# =======================================================================
# المشروع النهائي: نظام GadgetGrove لإدارة المخزون (النسخة الكاملة)
# =======================================================================

# --- الأب (Parent Class): القالب الأساسي لكل المنتجات ---
# هذا هو أساس كل شي. أي منتج في المحل لازم يكون عنده هذي البيانات والوظائف.
class Product:
    def __init__(self, product_id, name, price, quantity):  # المُنشئ، يشتغل أول ما نصنعوا منتج جديد
        self.id = product_id  # الرقم التعريفي الخاص بالمنتج
        self.name = name  # اسم المنتج
        self.price = price  # سعر المنتج
        self.quantity = quantity  # الكمية الموجودة في المخزن
        self.tags = set()  # مجموعة (set) لتخزين الوسوم، تمنع التكرار تلقائياً

    def add_tag(self, tag):  # دالة لإضافة وسم (tag) للمنتج
        self.tags.add(tag.lower())  # نضيفوا الوسم بالحروف الصغيرة عشان البحث يكون ساهل
        print(f"تمت إضافة الوسم '{tag}' للمنتج '{self.name}'.")  # نطبعوا رسالة تأكيد

    # هادي دالة الملخص الأصلية متاع الأب
    def get_summary(self):
        tags_str = f", الوسوم: {', '.join(self.tags)}" if self.tags else ""  # نجهزوا نص الوسوم لو كانت موجودة
        return f"النوع: منتج عادي, الرقم: {self.id}, الاسم: {self.name}, السعر: {self.price:.2f} دينار, الكمية: {self.quantity}{tags_str}"


# =======================================================================
# --- الأبناء (Child Classes): المنتجات المتخصصة التي ترث من الأب ---
# =======================================================================

# --- الابن الأول: الإلكترونيات ---
# لاحظ كيف كتبنا (Product) بين القوسين. هكي نقولوا لبايثون إن كلاس Electronics هو "ابن" لكلاس Product ويرث منه كل شي
class Electronics(Product):
    def __init__(self, product_id, name, price, quantity, warranty_period):  # المُنشئ الخاص بالابن
        # أول شي، ننادوا على مُنشئ الأب "super().__init__" عشان يدير خدمته الأساسية (يخزن الرقم والاسم والسعر والكمية)
        super().__init__(product_id, name, price, quantity)
        # بعد ما الأب يكمل خدمته، الابن يضيف الحاجة الجديدة اللي تخصه بس (فترة الضمان)
        self.warranty_period = warranty_period

    # أعدنا كتابة دالة الملخص الخاصة بالابن (هذا اسمه Method Overriding)
    def get_summary(self):
        base_summary = super().get_summary()  # أولاً، نجيبوا الملخص الأساسي من عند الأب
        # بعدين، نزيدوا عليه معلومة الضمان الجديدة، ونغيروا كلمة "منتج عادي" إلى "إلكترونيات"
        return f"{base_summary}, الضمان: {self.warranty_period} شهر".replace("النوع: منتج عادي", "النوع: إلكترونيات")


# --- الابن الثاني: الملابس ---
# نفس القصة، كلاس Clothing هو "ابن" ثاني لكلاس Product
class Clothing(Product):
    def __init__(self, product_id, name, price, quantity, size, color):  # المُنشئ الخاص بالملابس
        super().__init__(product_id, name, price, quantity)  # ننادوا على مُنشئ الأب أولاً
        self.size = size  # نضيفوا المقاس
        self.color = color  # نضيفوا اللون

    # حتى هو عنده نسخته الخاصة من دالة الملخص
    def get_summary(self):
        base_summary = super().get_summary()  # نجيبوا الملخص الأساسي من الأب
        # ونزيدوا عليه المقاس واللون
        return f"{base_summary}, المقاس: {self.size}, اللون: {self.color}".replace("النوع: منتج عادي", "النوع: ملابس")


# =======================================================================
# --- المدير: العقل المدبر الذي يدير كل أنواع المنتجات (الأب والأبناء) ---
# =======================================================================
class InventoryManager:
    def __init__(self):  # أول ما نصنعوا مدير، يجهز روحه بقائمة فاضية للمنتجات
        self.products = []
        self.next_product_id = 101  # ونجهزوا عداد للأرقام التعريفية يبدأ من 101

    def find_product_by_id(self, product_id):  # دالة مساعدة للبحث بالرقم التعريفي
        for product in self.products:  # تلف على كل المنتجات
            if product.id == product_id:  # لو لقت تطابق
                return product  # ترجع المنتج نفسه
        return None  # لو كملت اللفة وما لقتش، ترجع "لا شيء"

    def find_product_by_name(self, name):  # دالة مساعدة للبحث بالاسم
        for product in self.products:  # تلف على كل المنتجات
            if product.name.lower() == name.lower():  # تقارن بالاسم (بدون حساسية للحروف الكبيرة والصغيرة)
                return product  # ترجع المنتج نفسه
        return None  # لو ما لقتش، ترجع "لا شيء"

    def add_product(self, product_object):  # دالة الإضافة، تستقبل كائن منتج جاهز
        if self.find_product_by_name(product_object.name):  # قبل أي شي، تتأكد إن المنتج مش مكرر
            print(f"خطأ فادح: المنتج '{product_object.name}' موجود بالفعل. لا يمكن إضافته مرة أخرى.")
            return  # توقف العملية لو المنتج مكرر

        self.products.append(product_object)  # لو مش مكرر، تضيف المنتج لقائمة المخزن
        self.next_product_id += 1  # تزيد العداد عشان المنتج الجاي ياخذ رقم جديد
        print(f"\n>> نجحت العملية! المنتج '{product_object.name}' انضاف للمخزن.")
        print(f">> {product_object.get_summary()}")  # تطبع ملخصه

    def update_stock(self, product_id, new_quantity):  # دالة لتحديث الكمية
        product = self.find_product_by_id(product_id)  # تدور على المنتج بالرقم
        if product:  # لو لقاته
            if new_quantity >= 0:  # تتأكد إن الكمية مش بالسالب
                product.quantity = new_quantity  # تحدث الكمية
                print(f"تم تحديث كمية المنتج '{product.name}' إلى {new_quantity}.")
            else:
                print("خطأ: الكمية ما تجيش بالسالب.")
        else:  # لو ما لقتش المنتج
            print(f"خطأ: لا يوجد منتج بالرقم التعريفي {product_id}.")

    def list_all_products(self):  # دالة لعرض كل المخزون
        print("\n--- عرض كل المنتجات في المخزن حالياً ---")
        if not self.products:  # لو المخزن فاضي
            print("المخزن فاضي ما فيه شي.")
        else:
            for product in self.products:  # تلف على كل المنتجات
                # هنا قوة الـ OOP: المدير مش محتاج يعرف نوع المنتج، هو بس يقوله "اعطيني ملخصك"
                # وبايثون بروحها تختار الدالة الصح (get_summary متاع الأب أو الابن)
                print(product.get_summary())

    # --- دوال الميزات الإضافية ---
    def get_low_stock_report(self, threshold=10):  # دالة تقرير انخفاض المخزون
        print(f"\n--- تقرير المنتجات اللي كميتها أقل من {threshold} ---")
        low_stock_items = [p for p in self.products if p.quantity < threshold]  # تجيب كل المنتجات اللي كميتها أقل من 10
        if not low_stock_items:  # لو ما فيش
            print("لا توجد منتجات كميتها منخفضة حالياً.")
        else:
            for product in low_stock_items:  # لو فيه، تطبع تحذير لكل واحد
                print(f"تحذير: {product.name} (الكمية المتبقية: {product.quantity})")

    def calculate_total_value(self):  # دالة حساب القيمة الإجمالية للمخزون
        print("\n--- حساب القيمة الإجمالية للمخزون ---")
        # تجمع (سعر كل منتج * كميته) لكل المنتجات اللي في المخزن
        total_value = sum(p.price * p.quantity for p in self.products)
        print(f"القيمة الإجمالية لكل البضاعة في المخزن هي: {total_value:.2f} دينار")

    def find_products_by_tag(self, tag):  # دالة البحث بالوسم
        print(f"\n--- نتائج البحث عن الوسم: '{tag}' ---")
        found_items = [p for p in self.products if tag.lower() in p.tags]  # تجيب المنتجات اللي عندها الوسم المطلوب
        if not found_items:  # لو ما لقتش
            print("لا توجد منتجات بهذا الوسم.")
        else:
            for product in found_items:  # لو لقت، تطبع ملخصهم
                print(product.get_summary())


# =======================================================================
# --- الواجهة التفاعلية: البرنامج الرئيسي اللي يشغل كل شي ---
# =======================================================================
def main():
    manager = InventoryManager()  # نصنعوا "مدير" واحد بس هو اللي مسؤول عن كل شي
    print("--- مرحباً بك في نظام GadgetGrove لإدارة المخزون (النسخة النهائية) ---")

    while True:  # حلقة تكرار لا نهائية عشان البرنامج يفضل شغال
        print("\n" + "=" * 40)  # خط فاصل للتنظيم
        print("--- القائمة الرئيسية ---")  # نعرضوا الخيارات المتاحة للمستخدم
        print("1. إضافة منتج جديد")
        print("2. تحديث كمية منتج")
        print("3. البحث عن منتج (بالاسم أو الرقم)")
        print("4. عرض كل المخزون")
        print("--- التقارير والميزات المتقدمة ---")
        print("5. تشغيل تقرير انخفاض المخزون (أقل من 10)")
        print("6. حساب القيمة الإجمالية للمخزون")
        print("7. إدارة الوسوم (Tags)")
        print("8. الخروج من النظام")
        print("=" * 40)

        choice = input("اختار الإجراء اللي تبيه (1-8): ")  # ناخدوا اختيار المستخدم

        try:  # نبدأ "فخ الأخطاء" عشان نحموا البرنامج من الانهيار لو المستخدم دخل شي غلط
            if choice == '1':  # لو المستخدم اختار "إضافة منتج"
                print("\n--- اختر نوع المنتج ---")  # نعطوه قائمة بأنواع المنتجات المتاحة (الأب والأبناء)
                print("1. منتج عادي ")
                print("2. جهاز إلكتروني ")
                print("3. ملابس ")
                product_type = input("اكتب رقم النوع (1-3): ")  # ناخدوا نوع المنتج المطلوب

                # نطلبوا البيانات المشتركة بين كل الأنواع
                p_name = input("دخل اسم المنتج: ")
                p_price = float(input("دخل سعر المنتج: "))
                p_quantity = int(input("دخل الكمية المتوفرة: "))

                # شرط حماية لمنع القيم السالبة
                if p_price < 0 or p_quantity < 0:
                    print("خطأ: السعر والكمية لا يمكن أن يكونا بالسالب.")
                    continue  # نرجعوا لبداية الحلقة عشان المستخدم يعاود

                product_obj = None  # نجهزوا متغير فاضي عشان نخزنوا فيه المنتج الجديد
                if product_type == '1':  # لو اختار منتج عادي
                    product_obj = Product(manager.next_product_id, p_name, p_price,
                                          p_quantity)  # نصنعوا كائن من الأب Product
                elif product_type == '2':  # لو اختار إلكترونيات
                    warranty = int(input("دخل فترة الضمان بالأشهر: "))  # نطلبوا المعلومة الخاصة بالإلكترونيات
                    product_obj = Electronics(manager.next_product_id, p_name, p_price, p_quantity,
                                              warranty)  # نصنعوا كائن من الابن Electronics
                elif product_type == '3':  # لو اختار ملابس
                    size = input("دخل المقاس (e.g., L, M, S): ")  # نطلبوا المقاس
                    color = input("دخل اللون: ")  # نطلبوا اللون
                    product_obj = Clothing(manager.next_product_id, p_name, p_price, p_quantity, size,
                                           color)  # نصنعوا كائن من الابن Clothing
                else:  # لو دخل رقم غلط
                    print("خيار نوع المنتج غير صحيح. تم إلغاء العملية.")

                if product_obj:  # لو تم إنشاء المنتج بنجاح
                    manager.add_product(product_obj)  # نادوا على دالة الإضافة في المدير

            elif choice == '2':  # لو المستخدم اختار "تحديث كمية"
                p_id = int(input("دخل الرقم التعريفي (ID) للمنتج لتحديث كميته: "))  # نطلبوا الرقم التعريفي
                new_qty = int(input("دخل الكمية الجديدة: "))  # نطلبوا الكمية الجديدة
                manager.update_stock(p_id, new_qty)  # نادوا على دالة التحديث في المدير

            elif choice == '3':  # لو اختار "بحث"
                search_term = input(
                    "دخل اسم أو الرقم التعريفي (ID) للمنتج للبحث عنه: ")  # نطلبوا الكلمة اللي يبي يبحث بيها
                found_product = None  # نجهزوا متغير للنتيجة
                if search_term.isdigit():  # لو المدخل كان أرقام بس
                    found_product = manager.find_product_by_id(int(search_term))  # نبحثوا بالرقم
                else:  # لو كان فيه حروف
                    found_product = manager.find_product_by_name(search_term)  # نبحثوا بالاسم
                if found_product:  # لو لقينا المنتج
                    print("\n>> تم العثور على المنتج:")
                    print(found_product.get_summary())  # نطبعوا ملخصه
                else:  # لو ما لقيناش
                    print(f"\n>> لم يتم العثور على منتج بـ '{search_term}'.")

            elif choice == '4':  # لو اختار "عرض الكل"
                manager.list_all_products()  # نادوا على دالة العرض في المدير

            elif choice == '5':  # لو اختار "تقرير انخفاض المخزون"
                manager.get_low_stock_report()  # نادوا على دالة التقرير

            elif choice == '6':  # لو اختار "حساب القيمة الإجمالية"
                manager.calculate_total_value()  # نادوا على دالة الحساب

            elif choice == '7':  # لو اختار "إدارة الوسوم"
                print("\n--- إدارة الوسوم ---")
                print("1. إضافة وسم لمنتج")
                print("2. البحث عن منتجات بوسم معين")
                tag_choice = input("اختر عملية (1-2): ")  # نعطوه قائمة فرعية للوسوم
                if tag_choice == '1':  # لو يبي يضيف وسم
                    p_id = int(input("دخل الرقم التعريفي (ID) للمنتج: "))
                    product_to_tag = manager.find_product_by_id(p_id)  # ندوروا على المنتج
                    if product_to_tag:  # لو لقيناه
                        tag = input(f"دخل الوسم الذي تريد إضافته لـ '{product_to_tag.name}': ")
                        product_to_tag.add_tag(tag)  # نضيفوا له الوسم
                    else:
                        print("لم يتم العثور على المنتج بهذا الرقم.")
                elif tag_choice == '2':  # لو يبي يبحث بوسم
                    tag_to_find = input("دخل الوسم للبحث عن منتجاته: ")
                    manager.find_products_by_tag(tag_to_find)  # نادوا على دالة البحث بالوسم
                else:
                    print("خيار غير صحيح.")

            elif choice == '8':  # لو اختار "خروج"
                print("\n--- شكراً لاستخدامك النظام. إلى اللقاء! ---")
                break  # نكسروا الحلقة ونطلعوا من البرنامج

            else:  # لو دخل أي رقم تاني مش في القائمة
                print("\nخيار غير صحيح. الرجاء الاختيار من 1 إلى 8.")

        except ValueError:  # لو صار خطأ أثناء تحويل نص لرقم (مثلاً المستخدم كتب "أحمد" بدل السعر)
            print("\nخطأ فادح في الإدخال! الرجاء إدخال أرقام في الحقول الرقمية. حاول مرة أخرى.")
        except Exception as e:  # لأي خطأ عام أو غير متوقع ممكن يصير
            print(f"\nحدث خطأ غير متوقع: {e}")


# هذا السطر مهم جداً، هو اللي يتأكد إن دالة main تشتغل بس لما نشغلوا الملف مباشرة
# ويعتبر نقطة البداية الرسمية للبرنامج
if __name__ == "__main__":
    main()