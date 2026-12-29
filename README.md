Last updated: 2026-12-04

# مكتبة py3dbp للغة APL

مكتبة py3dbp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py3dbp`.

## التثبيت

```
عمار مكتبة تحميل py3dbp
```

أو من داخل مشروعك:

```apl
استورد py3dbp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py3dbp`، فلازم تكون متسطبة:

```
pip install py3dbp
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 22، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_3_دب_اوكسيلياري_ميثودس_جلب_حد_رقم_من_ديسيمالس` | `py3dbp.auxiliary_methods.get_limit_number_of_decimals` | دالة |
| `بي_3_دب_اوكسيلياري_ميثودس_ريكت_ينتيرسيكت` | `py3dbp.auxiliary_methods.rect_intersect` | دالة |
| `بي_3_دب_اوكسيلياري_ميثودس_ضبط_إلى_ديسيمال` | `py3dbp.auxiliary_methods.set_to_decimal` | دالة |
| `بي_3_دب_اوكسيلياري_ميثودس_ينتيرسيكت` | `py3dbp.auxiliary_methods.intersect` | دالة |
| `بي_3_دب_كونستانتس_اكسيس` | `py3dbp.constants.Axis` | دالة |
| `بي_3_دب_كونستانتس_روتاتيون_نوع` | `py3dbp.constants.RotationType` | دالة |
| `بي_3_دب_مين_باكير` | `py3dbp.main.Packer` | دالة |
| `بي_3_دب_مين_باكير_أضف_بين` | `py3dbp.main.Packer.add_bin` | دالة |
| `بي_3_دب_مين_باكير_أضف_عنصر` | `py3dbp.main.Packer.add_item` | دالة |
| `بي_3_دب_مين_باكير_باك` | `py3dbp.main.Packer.pack` | دالة |
| `بي_3_دب_مين_باكير_باك_إلى_بين` | `py3dbp.main.Packer.pack_to_bin` | دالة |
| `بي_3_دب_مين_بين` | `py3dbp.main.Bin` | دالة |
| `بي_3_دب_مين_بين_بوت_عنصر` | `py3dbp.main.Bin.put_item` | دالة |
| `بي_3_دب_مين_بين_جلب_إجمالي_ويغت` | `py3dbp.main.Bin.get_total_weight` | دالة |
| `بي_3_دب_مين_بين_جلب_فولوم` | `py3dbp.main.Bin.get_volume` | دالة |
| `بي_3_دب_مين_بين_فورمات_أرقام` | `py3dbp.main.Bin.format_numbers` | دالة |
| `بي_3_دب_مين_بين_نص` | `py3dbp.main.Bin.string` | دالة |
| `بي_3_دب_مين_عنصر` | `py3dbp.main.Item` | دالة |
| `بي_3_دب_مين_عنصر_جلب_ديمينسيون` | `py3dbp.main.Item.get_dimension` | دالة |
| `بي_3_دب_مين_عنصر_جلب_فولوم` | `py3dbp.main.Item.get_volume` | دالة |
| `بي_3_دب_مين_عنصر_فورمات_أرقام` | `py3dbp.main.Item.format_numbers` | دالة |
| `بي_3_دب_مين_عنصر_نص` | `py3dbp.main.Item.string` | دالة |
| `بي_3_دب_كونستانتس_اكسيس_DEPTH` | `py3dbp.constants.Axis.DEPTH` | ثابت |
| `بي_3_دب_كونستانتس_اكسيس_WIDTH` | `py3dbp.constants.Axis.WIDTH` | ثابت |
| `بي_3_دب_كونستانتس_اكسيس_هيغت` | `py3dbp.constants.Axis.HEIGHT` | ثابت |
| `بي_3_دب_كونستانتس_روتاتيون_نوع_RT_DHW` | `py3dbp.constants.RotationType.RT_DHW` | ثابت |
| `بي_3_دب_كونستانتس_روتاتيون_نوع_RT_DWH` | `py3dbp.constants.RotationType.RT_DWH` | ثابت |
| `بي_3_دب_كونستانتس_روتاتيون_نوع_RT_HDW` | `py3dbp.constants.RotationType.RT_HDW` | ثابت |
| `بي_3_دب_كونستانتس_روتاتيون_نوع_RT_HWD` | `py3dbp.constants.RotationType.RT_HWD` | ثابت |
| `بي_3_دب_كونستانتس_روتاتيون_نوع_RT_WDH` | `py3dbp.constants.RotationType.RT_WDH` | ثابت |
| `بي_3_دب_كونستانتس_روتاتيون_نوع_RT_WHD` | `py3dbp.constants.RotationType.RT_WHD` | ثابت |
| `بي_3_دب_مين_افتراضي_رقم_OF_ديسيمالس` | `py3dbp.main.DEFAULT_NUMBER_OF_DECIMALS` | ثابت |
