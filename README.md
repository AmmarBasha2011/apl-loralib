# مكتبة loralib للغة APL

مكتبة loralib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `loralib`.

## التثبيت

```
عمار مكتبة تحميل loralib
```

أو من داخل مشروعك:

```apl
استورد loralib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `loralib`، فلازم تكون متسطبة:

```
pip install loralib
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 24، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوراليب_ليرس_كونف_1_د` | `loralib.layers.Conv1d` | دالة |
| `لوراليب_ليرس_كونف_2_د` | `loralib.layers.Conv2d` | دالة |
| `لوراليب_ليرس_كونف_3_د` | `loralib.layers.Conv3d` | دالة |
| `لوراليب_ليرس_كونف_لو_RA` | `loralib.layers.ConvLoRA` | دالة |
| `لوراليب_ليرس_كونف_لو_RA_ترين` | `loralib.layers.ConvLoRA.train` | دالة |
| `لوراليب_ليرس_كونف_لو_RA_ريسيت_باراميتيرس` | `loralib.layers.ConvLoRA.reset_parameters` | دالة |
| `لوراليب_ليرس_كونف_لو_RA_فوروارد` | `loralib.layers.ConvLoRA.forward` | دالة |
| `لوراليب_ليرس_لو_RA_لير` | `loralib.layers.LoRALayer` | دالة |
| `لوراليب_ليرس_لينير` | `loralib.layers.Linear` | دالة |
| `لوراليب_ليرس_لينير_ترين` | `loralib.layers.Linear.train` | دالة |
| `لوراليب_ليرس_لينير_ريسيت_باراميتيرس` | `loralib.layers.Linear.reset_parameters` | دالة |
| `لوراليب_ليرس_لينير_فوروارد` | `loralib.layers.Linear.forward` | دالة |
| `لوراليب_ليرس_ميرجيد_لينير` | `loralib.layers.MergedLinear` | دالة |
| `لوراليب_ليرس_ميرجيد_لينير_ترين` | `loralib.layers.MergedLinear.train` | دالة |
| `لوراليب_ليرس_ميرجيد_لينير_ريسيت_باراميتيرس` | `loralib.layers.MergedLinear.reset_parameters` | دالة |
| `لوراليب_ليرس_ميرجيد_لينير_زيرو_حشو` | `loralib.layers.MergedLinear.zero_pad` | دالة |
| `لوراليب_ليرس_ميرجيد_لينير_فوروارد` | `loralib.layers.MergedLinear.forward` | دالة |
| `لوراليب_ليرس_ميرجيد_لينير_ميرج_AB` | `loralib.layers.MergedLinear.merge_AB` | دالة |
| `لوراليب_ليرس_يمبيدينج` | `loralib.layers.Embedding` | دالة |
| `لوراليب_ليرس_يمبيدينج_ترين` | `loralib.layers.Embedding.train` | دالة |
| `لوراليب_ليرس_يمبيدينج_ريسيت_باراميتيرس` | `loralib.layers.Embedding.reset_parameters` | دالة |
| `لوراليب_ليرس_يمبيدينج_فوروارد` | `loralib.layers.Embedding.forward` | دالة |
| `لوراليب_وتيلس_لورا_حالة_قاموس` | `loralib.utils.lora_state_dict` | دالة |
| `لوراليب_وتيلس_مارك_فقط_لورا_اس_ترينابل` | `loralib.utils.mark_only_lora_as_trainable` | دالة |
