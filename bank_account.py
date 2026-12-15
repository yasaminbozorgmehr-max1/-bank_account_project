"""
پروژه پایانی کارگاه کامپیوتر
موضوع: سیستم مدیریت حساب بانکی (BankAccount)
"""

class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._history = []
        self._is_active = True
        
        # مقداردهی موجودی از طریق setter برای اعتبارسنجی خودکار
        self.balance = balance

    @property
    def is_active(self) -> bool:
        """بررسی فعال بودن حساب"""
        return self._is_active

    @property
    def balance(self) -> float:
        """دریافت موجودی حساب"""
        return self._balance

    @balance.setter
    def balance(self, value: float):
        """اعتبارسنجی و تنظیم موجودی حساب"""
        if hasattr(self, '_is_active') and not self._is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = float(value)

    @property
    def history(self) -> list:
        """بازگرداندن یک کپی مستقل از تاریخچه برای جلوگیری از تغییر مستقیم بیرون از کلاس"""
        return list(self._history)

    def deposit(self, amount: float):
        """واریز وجه به حساب"""
        if not self._is_active:
            raise ValueError("حساب مسدود است")
        if amount <= 0:
            raise ValueError("مبلغ واریز باید بیشتر از صفر باشد")
        
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount: float):
        """برداشت وجه از حساب"""
        if not self._is_active:
            raise ValueError("حساب مسدود است")
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید بیشتر از صفر باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    def close_account(self):
        """مسدود و غیرفعال کردن حساب"""
        self._is_active = False

    # متدهای جادویی (Dunder Methods)
    def __len__(self):
        """تعداد تراکنش‌های ثبت‌شده در تاریخچه"""
        return len(self._history)

    def __getitem__(self, index):
        """دسترسی ایندکسی به تراکنش‌ها: account[i]"""
        return self._history[index]

    def __str__(self):
        """نمایش خوانا برای کاربر"""
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        """نمایش رسمی و فنی شیء"""
        return f"BankAccount('{self.owner}', {self.balance})"

    def __eq__(self, other):
        """بررسی برابری موجودی دو حساب"""
        if isinstance(other, BankAccount):
            return self.balance == other.balance
        return False

    def __lt__(self, other):
        """بررسی کوچکتر بودن موجودی"""
        if isinstance(other, BankAccount):
            return self.balance < other.balance
        return NotImplemented

    def __gt__(self, other):
        """بررسی بزرگتر بودن موجودی (موردنیاز سناریوی تست صفحه ۶)"""
        if isinstance(other, BankAccount):
            return self.balance > other.balance
        return NotImplemented

    def __add__(self, other):
        """ترکیب دو حساب و ایجاد حساب جدید مشترک"""
        if isinstance(other, BankAccount):
            new_owner = f"{self.owner} & {other.owner}"
            new_balance = self.balance + other.balance
            return BankAccount(new_owner, new_balance)
        return NotImplemented

    def __iadd__(self, amount):
        """پشتیبانی از عملگر += مشابه واریز وجه"""
        self.deposit(amount)
        return self

    def __float__(self):
        """تبدیل حساب به عدد اعشاری برابر با موجودی"""
        return float(self.balance)

    def __bool__(self):
        """بررسی وضعیت حساب: فعال بودن و داشتن موجودی غیرصفر"""
        return self._is_active and (self.balance > 0)


def main():
    print("--- ۱. ساخت حساب اولیه ---")
    acc1 = BankAccount("Ali", 5000)
    print(acc1)
    print(repr(acc1))

    print("\n--- ۲. واریز و برداشت ---")
    acc1.deposit(2000)
    acc1.withdraw(1000)
    acc1 += 500  # تست عملگر +=
    print(f"موجودی فعلی: {acc1.balance}")
    print(f"تعداد تراکنش‌ها: {len(acc1)}")
    print(f"اولین تراکنش: {acc1[0]}")
    print(f"کل تاریخچه: {acc1.history}")

    print("\n--- ۳. آزمون خطای موجودی منفی و برداشت نامعتبر ---")
    try:
        acc1.withdraw(100000)
    except ValueError as e:
        print(f"خطای مدیریت‌شده: {e}")

    print("\n--- ۴. مقایسه و جمع دو حساب ---")
    acc2 = BankAccount("Reza", 3000)
    print(f"آیا موجودی علی از رضا بیشتر است؟ {acc1 > acc2}")
    
    joint_account = acc1 + acc2
    print(f"حساب مشترک جدید: {joint_account}")

    print("\n--- ۵. بررسی تبدیل نوع داده (float و bool) ---")
    print(f"تبدیل به float: {float(acc1)}")
    if acc1:
        print("حساب فعال است و موجودی دارد.")

    print("\n--- ۶. بستن حساب و آزمون عملیات پس از مسدودسازی ---")
    acc2.close_account()
    try:
        acc2.deposit(1000)
    except ValueError as e:
        print(f"خطای مسدود بودن حساب: {e}")


if __name__ == "__main__":
    main()
