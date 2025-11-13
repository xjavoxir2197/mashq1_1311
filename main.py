# Ish haqini o'zgartirish va ko'rish uchun ruxsat beruvchi maxsus identifikator (token)
# Real tizimda bu yerda murakkabroq tekshiruv mexanizmi bo'ladi.
HR_TOKEN = "HR_MAXFIY_KOD_123"

class Employee:
    """
    Asosiy Xodim klassi.
    Ism, lavozim va ish haqi maxfiy (private) qilingan.
    """
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = salary  # Maxfiy ish haqi
        print(f"Xodim yaratildi: {self.__name} ({self.__position})")

    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def set_salary(self, new_salary, calling_object=None):
        """
        Ish haqini o'zgartirish metodi. Faqat HR xodimi orqali chaqirilganda ruxsat beriladi.
        `calling_object` orqali kim chaqirayotganini tekshiramiz.
        """
        # Faqat HR klassidan meros olgan ob'ekt chaqirayotganini tekshirish
        if isinstance(calling_object, HR):
            if new_salary > 0:
                self.__salary = new_salary
                print(f"✅ {self.__name} xodimining ish haqi {new_salary} so'mga yangilandi. (HR tomonidan)")
            else:
                print("❌ Xatolik: Ish haqi musbat son bo'lishi kerak.")
        else:
            # print(type(calling_object)) # Kim chaqirganini ko'rish uchun
            print("❌ Ruxsat yo'q: Ish haqini faqat HR xodimi o'zgartira oladi.")

    def get_salary(self, calling_object=None):
        """
        Ish haqini ko'rish metodi. Faqat Manager klassidan chaqirilganda haqiqiy qiymatni qaytaradi.
        """
        # Faqat Manager klassidan meros olgan ob'ekt chaqirayotganini tekshirish
        if isinstance(calling_object, Manager):
            return self.__salary
        else:
            return "Maxfiy"


class Manager(Employee):
    """
    Employee klassidan meros olgan Menejer klassi.
    Xodimlarning ish haqini ko'rish huquqiga ega.
    """
    def __init__(self, name, salary):
        # Manager lavozimini o'rnatish
        super().__init__(name, "Manager", salary)

    def view_employee_salary(self, employee):
        """
        Qo'l ostidagi xodimning ish haqini ko'rish uchun metod.
        """
        # `self` ni (ya'ni, manager ob'ektini) chaqiruvchi ob'ekt sifatida yuboramiz
        salary = employee.get_salary(calling_object=self)
        print(f"Manager ({self.get_name()}): {employee.get_name()} ({employee.get_position()}) ish haqi: {salary}")


class HR(Employee):
    """
    Employee klassidan meros olgan HR (Kadrlar) klassi.
    Ish haqini o'zgartirish huquqiga ega.
    """
    def __init__(self, name, salary):
        # HR lavozimini o'rnatish
        super().__init__(name, "HR", salary)

    def update_employee_salary(self, employee, new_salary):
        """
        Xodimning ish haqini yangilash uchun metod.
        """
        # `self` ni (ya'ni, HR ob'ektini) chaqiruvchi ob'ekt sifatida yuboramiz
        employee.set_salary(new_salary, calling_object=self)


# --- Kodni sinab ko'rish ---

# Xodimlar obyektlarini yaratish
employee_a = Employee("Rustam Soliyev", "Dasturchi", 7000000)
manager_b = Manager("Javohir Saidov", 12000000)
hr_c = HR("Shirin Alimova", 9000000)

print("\n--- 1. Ish haqini ko'rish huquqini sinash (get_salary) ---")

# a) Manager ko'radi (Ruxsat bor)
manager_b.view_employee_salary(employee_a)
# Chiqish: Manager (Javohir Saidov): Rustam Soliyev (Dasturchi) ish haqi: 7000000

# b) HR ko'radi (Ruxsat yo'q - FAQAT MANAGER kerak)
hr_salary_view = employee_a.get_salary(calling_object=hr_c)
print(f"HR ({hr_c.get_name()}) orqali ko'rish: {hr_salary_view}")
# Chiqish: HR (Shirin Alimova) orqali ko'rish: Maxfiy

# c) Xodim o'zi ko'radi (Ruxsat yo'q)
employee_salary_view = employee_a.get_salary() # calling_object=None
print(f"Xodim ({employee_a.get_name()}) orqali ko'rish: {employee_salary_view}")
# Chiqish: Xodim (Rustam Soliyev) orqali ko'rish: Maxfiy


print("\n--- 2. Ish haqini o'zgartirish huquqini sinash (set_salary) ---")

# a) HR o'zgartiradi (Ruxsat bor)
hr_c.update_employee_salary(employee_a, 8500000)
# Chiqish: ✅ Rustam Soliyev xodimining ish haqi 8500000 so'mga yangilandi...

# b) Manager o'zgartirmoqchi bo'ladi (Ruxsat yo'q)
employee_a.set_salary(10000000, calling_object=manager_b)
# Chiqish: ❌ Ruxsat yo'q: Ish haqini faqat HR xodimi o'zgartira oladi.

# c) Xodim o'zi o'zgartirmoqchi bo'ladi (Ruxsat yo'q)
employee_a.set_salary(9000000, calling_object=employee_a)
# Chiqish: ❌ Ruxsat yo'q: Ish haqini faqat HR xodimi o'zgartira oladi.

print("\n--- 3. Yangi balansni Manager tekshiradi ---")
manager_b.view_employee_salary(employee_a)
# Chiqish: Manager (...): Rustam Soliyev (...) ish haqi: 8500000
