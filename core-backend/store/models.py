from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(unique=True, verbose_name="آدرس سئو (Slug)")

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="دسته‌بندی")
    name = models.CharField(max_length=255, verbose_name="نام محصول")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت")
    stock = models.IntegerField(default=0, verbose_name="موجودی انبار")
    image = models.ImageField(upload_to='products/images/', blank=True, null=True, verbose_name="تصویر محصول")
    
    # --- فیلدهای جدیدی که برای یک سایت تخصصی قهوه اضافه کردیم ---
    origin = models.CharField(max_length=100, blank=True, null=True, verbose_name="خاستگاه (مثلاً کلمبیا)")
    roast_level = models.CharField(max_length=50, blank=True, null=True, verbose_name="میزان رست (مثلاً مدیوم - دارک)")
    flavor_profile = models.CharField(max_length=255, blank=True, null=True, verbose_name="طعم‌یادها (مثلاً شکلات تلخ و فندق)")
    weight = models.IntegerField(default=250, help_text="وزن به گرم", verbose_name="وزن (گرم)")
    # --------------------------------------------------------

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name