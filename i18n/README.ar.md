<p align="center">
  <img src="https://raw.githubusercontent.com/B4N1-com/b4n1-boost/master/docs/cover.png" alt="B4N1 Boost — More speed. More power. Greater potential." width="100%" />
</p>

<div align="center">

# 📦 b4n1-boost

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**المسرع متعدد اللغات. نواة أصلية واحدة وسبعة حزم تطوير برامج (SDK) — Python, Node.js, Ruby, PHP, Java, .NET و Go. JSON أسرع بمقدار 3-5 مرات، والضغط أسرع بنحو 21 مرة (يتم قياسه)، وذاكرة تخزين مؤقت للاستجابة، وفلتر ازدهار، وقاطع دائرة في كل مركز SDK.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-boost.svg)](https://pypi.org/project/b4n1-boost/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-boost.svg)](https://pypi.org/project/b4n1-boost/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-boost.svg)](https://pepy.tech/project/b4n1-boost)
[![npm](https://img.shields.io/npm/v/b4n1-boost.svg)](https://www.npmjs.com/package/b4n1-boost)
[![npm downloads](https://img.shields.io/npm/dm/b4n1-boost.svg)](https://www.npmjs.com/package/b4n1-boost)
[![NuGet](https://img.shields.io/nuget/v/B4n1.Boost.svg)](https://www.nuget.org/packages/B4n1.Boost)
[![NuGet downloads](https://img.shields.io/nuget/dt/B4n1.Boost.svg)](https://www.nuget.org/packages/B4n1.Boost)
[![RubyGems](https://img.shields.io/gem/v/b4n1-boost.svg)](https://rubygems.org/gems/b4n1-boost)
[![Packagist](https://img.shields.io/packagist/v/b4n1/boost.svg)](https://packagist.org/packages/b4n1/boost)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-boost/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-boost/sdks/go)

**SDK اللغات:** Python · JavaScript · Java · C# · Ruby · PHP · Go · [b4n1لانج](https://b4n1.com/en/products/lang/) — أغلفة رقيقة فوق قلب أصلي واحد، بالإضافة إلى ذلك b4n1lang، لغتنا المجمعة للاتصال B4N1 القدرات مباشرة.

> 📚 **الدليل الكامل (التثبيت، البرامج الوسيطة، المسرعات، الأداء):**
> **[https://b4n1-com.github.io/b4n1-boost/](https://b4n1-com.github.io/b4n1-boost/)**

</div>

## 🖥 دعم المنصة

| منصة | أبنية |
|----------|---------------|
| **Linux** | x86_64, aarch64 |
| **macOS** | x86_64,arm64 (أبل سيليكون) |
| **Windows** | x86_64 |

**الثنائيات المترجمة مسبقًا لكل نظام أساسي وكل لغة** — لا يلزم وجود مترجم، فهو يعمل خارج الصندوق.

---

## 📦 التثبيت — 7 سجلات، 1 نواة

| التسجيل | لغة | طَرد | يأمر |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-boost` | `pip install b4n1-boost` |
| **npm** | Node.js | `b4n1-boost` | `npm install b4n1-boost` |
| **NuGet** | .NET / C# | `B4N1.Boost` | `dotnet add package B4N1.Boost` |
| **Maven** | Java / Kotlin | `com.b4n1:boost` | `implementation 'com.b4n1:boost:0.6.4'` (0.6.8 معلق بتاريخ Maven المركزية) |
| **RubyGems** | Ruby / Rack | `b4n1-boost` | `gem install b4n1-boost` |
| **Packagist** | PHP / Laravel | `b4n1/boost` | `composer require b4n1/boost` |
| **Go** | Go 1.23+ | `b4n1-boost/sdks/go` | `go get github.com/B4N1-com/b4n1-boost/sdks/go` |

جميع الحزم السبعة تشحن ** نفس النواة الأصلية ** (مترجمة مسبقًا، بدون مترجم
ضروري). ال Python عجلة بالإضافة إلى ذلك حزم HTTP مجموعة البرمجيات الوسيطة، و
ال Ruby/PHP/Go تقوم الحزم بتجميع lib الأصلي لمنصتهم.

---

**اللغات:** [العربية](README.ar.md) · [الألمانية](README.de.md) · [الإسبانية](README.es.md) · [الفرنسية](README.fr.md) · [الهندية](README.hi.md) · [الإيطالية](README.it.md) · [الصفحة الرئيسية](README.ja.md) · [한국어](README.ko.md) · [البرتغالية (BR)](README.pt-BR.md) · [الروسية](README.ru.md) · [中文](README.zh-CN.md)

## 🧩 ما كل SDK يعطيك

| القدرة | Python | Node.js | Java / Kotlin | .NET | Ruby | PHP | Go |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| ذاكرة التخزين المؤقت للاستجابة (LRU + TTL) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| مرشح بلوم | — | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| قاطع الدائرة | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| ضغط Gzip / Zstd | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| تصغير HTML | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| JSON تصديق | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| HTTP البرامج الوسيطة (الضغط، ETag، CORS، حد المعدل، رؤوس الأمان، إلغاء الضغط، التحقق من الصحة) | ✅ | يعبر | — | أسب.نت | Rack | Laravel | — |
| ZSTD تخفيف الضغط | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| مهام الخلفية (لا يوجد Redis ولا الكرفس) | ✅ | ✅ | ✅ | ✅ | — | — | — |
| ضغط بروتلي | ✅ | — | — | — | — | — | — |
| التصغير (CSS / JS) + HTML → Markdown | ✅ | — | — | — | — | — | — |
| التحقق من صحة JWT | ✅ | — | — | — | — | — | — |
| JSON المحرك 3.1-5.0x أسرع | ✅ | — | — | — | — | — | — |
| Django مسرعات ORM / DRF / SQLAlchemy | ✅ | — | — | — | — | — | — |

الضغط + التصغير + JSON الأساسية هي ** نفس المكالمة الأصلية على الإطلاق
سبع لغات** (واحدة من C-ABI، تم اختبارها بموجب عقد لكل لغة). ذاكرة التخزين المؤقت، ازهر
يتم اختبار الفلتر وقاطع الدائرة وإزالة الضغط zstd في كل منها
SDK, Ruby, PHP و Go متضمن - نفس الجوهر، نفس السلوك الذي تم اختباره بشكل ملحوظ.

---

## ⚡ لمحة سريعة عن الأداء

| عنصر | متري | مقابل ستدليب |
|---|---|---|
| **JSON مقالب ** (المحرك الأصلي) | 3.1-5.0x أسرع من stdlib `json` | Python السطح، مقاس 2026-10-21 |
| **Gzip** (أصلي) | ~1.0x مقابل مستوى stdlib gzip 6 | حمولات 1 ميجا بايت (gzip الأصلي هو المستوى 4) |
| **Zstd** (أصلي) | ~21x أسرع (المستوى 1 مقابل gzip 4) | حمولات 1 ميجابايت |
| ** بروتلي ** (محلي) | أفضل نسبة، أبطأ بحوالي 1.6 مرة من gzip | حمولات 1 ميجابايت |
| ** تسلسل DRF ** | لم يتم قياسه بعد | مجموعة الاستعلام → JSON |
| **Django أو آر إم ** | نسخة بوستجرس | إدراج بالجملة الأصلي |
| **حجم العجلة** | ~1.4 ميجابايت | أصلي، لا حاجة إلى مترجم |
| ** لا يوجد GIL جاهز ** | Python 3.13+ | دعم الخيوط الحرة |
| **الاختبارات** | 1253 مرور | النواة 346 + Python 907 بالإضافة إلى SDK جناح العقد ×7 |

---

## 🚀 بداية سريعة

### جربه بأمر واحد (بدون اتصال، بدون إعداد)

```bash
pip install b4n1-boost
b4n1-boost demo          # live numbers from the engine, on your machine
b4n1-boost docs --list   # the manual, bundled inside the binary
```

`b4n1-boost demo` يدير المعيار الخاص بالمحرك حيث يتم تنفيذه و
يطبع ما تم قياسه للتو - لا توجد أرقام مخزنة، ولا إسقاطات، ولا شبكة.
تتم طباعة المضاعفات التاريخية لكل إطار كتقديرات، مصنفة
كما.

هل تفضل ملفًا يمكنك تسليمه؟ `bash scripts/build-demo-bundle.sh` (أو
`bash cli.sh boost bundle` من جذر الإطار) يبني قائمة بذاتها
الرمز البريدي مع الملعب، والدليل الكامل، والثنائي وأمر واحد
`demo.sh`.

### النواة المشتركة (Python, Node.js, Java, .NET)

ذاكرة التخزين المؤقت للاستجابة، ومرشح الازدهار، وقاطع الدائرة - نفس البدائيات الأصلية الموجودة
هذه SDK الأربعة. تم اختبار العقد في جميع الأربعة.

**Node.js**
```javascript
const { ResponseCache, BloomFilter, CircuitBreaker } = require('b4n1-boost/core.js');

const cache = new ResponseCache(1024);                       // capacity
cache.set('user:1', JSON.stringify({ id: 1 }), 200, 60);    // key, body, status, ttl (s)

const seen = new BloomFilter(100_000, 0.01);                // expected items, fp rate
if (!seen.checkAndSet('already-processed')) { /* first time we see it */ }

const breaker = new CircuitBreaker(5, 2, 30);               // threshold, successes, timeout (s)
if (!breaker.allows()) return fallback();
```

**.NET**
```csharp
using B4N1.Boost;

using var cache = new NativeResponseCache(1024);
cache.Set("user:1", Encoding.UTF8.GetBytes("{\"id\":1}"), 200, 60);

using var seen = new NativeBloomFilter(100_000, 0.01);
bool firstTime = !seen.CheckAndSet("already-processed");

var breaker = new NativeCircuitBreaker(5, 2, 30);
if (!breaker.Allows) return Fallback();
```

**Java / Kotlin**
```java
import com.b4n1.boost.NativeResponseCache;

try (NativeResponseCache cache = new NativeResponseCache(8)) {
    cache.set("user:1", "{\"id\":1}".getBytes(StandardCharsets.UTF_8), 200, 60_000);
}
```

**Python**
```python
from b4n1_boost import ResponseCache

cache = ResponseCache(1024, 60)                   # capacity, default TTL (s)
cache.set("user:1", b'{"id":1}', [], 200)         # key, body, headers, status
```

### محرك ضغط

**Node.js**
```javascript
const boost = require('b4n1-boost');

const zstd = boost.compressZstd(payload);      // ~21x faster than gzip level 4 (1MB)
const back = boost.decompressZstd(zstd);
const min  = boost.minifyHtml(html);
```

**.NET**
```csharp
var zstd = NativeBoost.CompressZstd(payload);
```

**Java / Kotlin**
```java
byte[] zstd = Boost.compressZstd(data, 3);
```

**Ruby**
```ruby
require 'boost'

zstd = B4N1::Boost.compress_zstd(payload)
min  = B4N1::Boost.minify_html(html)
ok   = B4N1::Boost.json_valid?(body)
```

**PHP**
```php
use B4N1\Boost;

$zstd = Boost::compressZstd($payload);
$min  = Boost::minifyHtml($html);
$ok   = Boost::isJsonValid($body);
```

**Go**
```go
import boost "github.com/B4N1-com/b4n1-boost/sdks/go"

zstd, _ := boost.CompressZstd(payload, 3)
min := boost.MinifyHTML(html)
ok := boost.IsJSONValid(body)
```

### البرمجيات الوسيطة Express / ASP.NET

```javascript
const express = require('express');
const boostMiddleware = require('b4n1-boost/express');

app.use(boostMiddleware({ minifyHtml: true, gzipLevel: 4 }));
```

> 📚 الاستخدام الكامل لكل لغة موجود في **[الدليل](https://b4n1-com.github.io/b4n1-boost/)**.

---

## 🐍 Python مجموعة (البرامج الوسيطة + المسرعات)

ال Python الحزمة هي الأكثر اكتمالا: كل شيء أعلاه، بالإضافة إلى HTTP
مجموعة البرمجيات الوسيطة ومسرعات الإطار.

```bash
pip install b4n1-boost
```

العجلات الأصلية المترجمة مسبقًا لـ Linux (x86_64 + آرتش64)، macOS (x86_64 + أبل سيليكون)، و Windows (x86_64). لا يوجد مترجم المطلوبة.

** معتمد Python الإصدارات:** 3.10، 3.11، 3.12، 3.13

### Django
```python
import b4n1_boost
report = b4n1_boost.install_django()
# Appends DjangoBoostMiddleware to settings.MIDDLEWARE
# Report shows: {'framework': 'Django', 'middleware_installed': True, ...}
```

### FastAPI
```python
from fastapi import FastAPI
import b4n1_boost

app = FastAPI()
b4n1_boost.install_fastapi(app)
```

### Flask
```python
from flask import Flask
import b4n1_boost

app = Flask(__name__)
b4n1_boost.install_flask(app)
```

### الكشف التلقائي
```python
import b4n1_boost
b4n1_boost.autoboost()  # Detects Django/FastAPI/Flask automatically
```

### سطر واحد تثبيت جميع البرامج الوسيطة
```python
import b4n1_boost
report = b4n1_boost.boost_all()
# Applies: compression + ETag + security headers + CORS + rate limiting + health check
# Returns: {'framework': 'Django', 'applied': ['compression', 'etag', ...], 'middleware_count': 6}
```

---

## 🔧 المميزات

### JSON التسلسل (3.1-5.0x أسرع من stdlib `json`)
```python
from b4n1_boost import NativeJson, canonicalize_json, validate_json

# Fast JSON dumps (native engine, 3.1-5.0x faster than stdlib `json`)
result = NativeJson.dumps({"users": [...]})

# Direct native path (no intermediate conversion)
result = NativeJson.dumps_direct(data)

# Batch: serialize N objects in a single GIL acquire
results = NativeJson.batch_dumps([obj1, obj2, obj3])

# Canonicalize: sorted keys, compact form (accepts str or dict)
canonicalize_json({"z": 1, "a": 2})  # '{"a":2,"z":1}'

# Fast JSON validation
validate_json('{"valid": true}')  # True
```

### الضغط (أسرع بحوالي 21 مرة من مستوى gzip 4، وخالي من GIL)
```python
from b4n1_boost import py_compress_zstd, py_compress_gzip, py_compress_brotli

compressed = py_compress_zstd(payload)   # ~21x faster than gzip level 4 (1MB)
compressed = py_compress_brotli(payload) # Best ratio (slower than gzip)
compressed = py_compress_gzip(payload)   # ~1.0x vs stdlib gzip level 6

# Static file compression
from b4n1_boost import compress_static_file, compress_static_dir
compress_static_file("app/static/app.js", algorithm="zstd")
compress_static_dir("app/static/", algorithm="zstd")
```

### البرمجيات الوسيطة المدركة لنوع المحتوى
```python
from b4n1_boost.middleware import B4N1BoostCompressionMiddleware

# Automatically skips: images, video, audio, fonts, archives, already-compressed
app.wsgi_app = B4N1BoostCompressionMiddleware(app.wsgi_app, min_size=1024)

# For FastAPI/ASGI (streaming support)
from b4n1_boost.middleware import FastAPIBoostCompressionMiddleware
app.add_middleware(FastAPIBoostCompressionMiddleware)
```

### ETag / 304 التخزين المؤقت
```python
from b4n1_boost.middleware import ETagMiddleware
app.wsgi_app = ETagMiddleware(app.wsgi_app)
```

### الحد من المعدل
```python
from b4n1_boost.middleware import RateLimitMiddleware
app.wsgi_app = RateLimitMiddleware(app.wsgi_app, max_requests=100, window_seconds=60)
```

### رؤوس الأمان
```python
from b4n1_boost.middleware import SecurityHeadersMiddleware
app.wsgi_app = SecurityHeadersMiddleware(app.wsgi_app)
# Adds: X-Content-Type-Options, X-Frame-Options, HSTS, X-XSS-Protection, etc.
```

### كورس
```python
from b4n1_boost.middleware import CORSMiddleware
app.wsgi_app = CORSMiddleware(app.wsgi_app, allow_origins=["https://example.com"])
```

### فحص الصحة
```python
from b4n1_boost.middleware import HealthCheckMiddleware
app.wsgi_app = HealthCheckMiddleware(app.wsgi_app, path="/health")
# GET /health → 200 {"status": "ok"}
```

### ضغط WebSocket (RFC 7692 تفريغ الرسالة)
```python
from b4n1_boost import WebSocketCompressionMiddleware

# ASGI (FastAPI / Starlette): wrap the app
app = WebSocketCompressionMiddleware(app, enabled=True)
```
يضغط النص والإطارات الثنائية أعلى من العتبة، فقط عندما يكون العميل
العروض `permessage-deflate`. مرتبة الشرف `server_max_window_bits` و
`server_no_context_takeover`; لا يضغط مطلقًا إطارات التحكم (إغلاق/بينج/بونج)
ولا تلمس الإطارات الصغيرة أبدًا. إذا فشل الضغط، يتم تسليم الرسالة
الخام بدلا من إسقاطها. تبديل مع `B4N1_BOOST_WS=false`.

### المقاييس (بروميثيوس / القياس عن بعد المفتوح)
```python
from b4n1_boost import MetricsExporter
from b4n1_boost.middleware import metrics

exporter = MetricsExporter(metrics)          # or MetricsExporter(metrics, "otel")
app.wsgi_app = exporter.wsgi_app(environ)    # mount at /metrics
# ASGI: app.mount("/metrics", exporter.asgi_app)
```
`GET /metrics` إرجاع تنسيق النص بروميثيوس؛ `GET /metrics?format=otel`
يعود أ JSON لقطة. يعرض `total_compressions`, `total_bytes_in`,
`total_bytes_out`, `compression_ratio`, `space_saved_pct` و
`compressions_by_algorithm{algorithm=...}`. مجموعة الملصقات مغلقة —
خوارزمية غير متوقعة تطوي `other`، لذلك لا يمكن أن تنمو حركة المرور في السلسلة
عدد.

### طبقة ذاكرة التخزين المؤقت
```python
from b4n1_boost.advanced import ResponseCache

cache = ResponseCache(capacity=1000, default_ttl=300)
cache.set("/users", b'{"ok":true}', [], 200)
body, headers, status = cache.get("/users")
```

### Django مسرع ORM
```python
from b4n1_boost.django_accelerator import bulk_insert_native, FastModelMixin

# PostgreSQL COPY — native bulk insert (speed not measured yet)
bulk_insert_native(MyModel, [
    {"name": "Alice", "email": "alice@example.com"},
    {"name": "Bob", "email": "bob@example.com"},
])
```

### DRF مسرع التسلسل
```python
from b4n1_boost.drf_accelerator import fast_serialize, FastSerializerMixin

# queryset → JSON without DRF overhead (speed not measured yet)
json_bytes = fast_serialize(queryset, fields=["id", "name", "email"])

# Mixin for existing serializers
class MySerializer(FastSerializerMixin, serializers.ModelSerializer):
    class Meta:
        model = MyModel
        fields = ["id", "name"]
```

### التحقق من صحة JWT
```python
from b4n1_boost.advanced import validate_jwt

# Native HMAC-SHA256 (no PyJWT dependency required)
payload = validate_jwt(token, secret="my-secret", algorithm="HS256")
```

### تصغير HTML/CSS/JS
```python
from b4n1_boost.advanced import minify_html, minify_css, minify_js

minified = minify_html("<html>  <body>  Hello  </body>  </html>")
```

### HTML → تخفيض السعر (الوكيل)
```python
from b4n1_boost import html_to_markdown

markdown = html_to_markdown("<h1>Title</h1><p>Content with <b>bold</b></p>")
# → "# Title\n\nContent with **bold**"
```

### القياس عن بعد
```python
from b4n1_boost import (
    telemetry_init,
    telemetry_capture_error,
    telemetry_log_info,
    telemetry_log_phase,
    telemetry_flush,
)

telemetry_init(app="b4n1-boost")
telemetry_capture_error("something failed", {"user": "123"})
telemetry_log_info("Request processed", {"phase": "http"})
telemetry_log_phase("http", "ok", 12)
telemetry_flush()
```

### عامل الخلفية (صفر GIL)
```python
from b4n1_boost import (
    worker_compress,
    worker_decompress,
    worker_minify,
    worker_jwt_validate,
)

# Heavy ops offloaded to the background worker — the caller does not hold
# the GIL while they run
compressed = worker_compress(data, "zstd")
restored = worker_decompress(compressed)
markup = worker_minify(html, "html")
claims = worker_jwt_validate(token, secret)
```

---

## 🔍 الحالة والتشخيص

```python
import b4n1_boost
print(b4n1_boost.status())
# {'version': '0.6.8', 'native_extension': True, 'features': [...]}
```

```python
# Run hardware benchmarks
report = b4n1_boost.run_benchmarks(iterations=100_000)
```

```python
# Generate fresh HTML status report
# python3 generate_report.py --open
```

---

## 🔗 الروابط

- موقع إلكتروني: https://b4n1.com
- PyPI: https://pypi.org/project/b4n1-boost
- npm: https://www.npmjs.com/package/b4n1-boost
- NuGet: https://www.nuget.org/packages/B4N1.Boost
- Maven المركزية: https://central.sonatype.com/artifact/com.b4n1/boost
- RubyGems: https://rubygems.org/gems/b4n1-boost
- Packagist: https://packagist.org/packages/b4n1/boost
- Go: https://pkg.go.dev/github.com/B4N1-com/b4n1-boost/sdks/go
- المستودع: https://github.com/B4N1-com/b4n1-boost
- الترخيص: https://b4n1.com/licensing أو `b4n1@b4n1.com`
- تاريخ الإصدار: [docs/src/versions.md](../docs/src/versions.md)

---

## 📄 الترخيص

** ترخيص مصدر الأعمال 1.1 (`BUSL-1.1`)** — لاحظ أن هذا *ليس* معرف SPDX `BSL-1.1`، والذي يدل على Boost Software License.

- **مجانًا** للتطوير والتقييم والاختبار والمشاريع الشخصية والشركات الناشئة التي تقل عائداتها السنوية عن **100 ألف دولار أمريكي**.
- **الترخيص التجاري** مطلوب للمؤسسات >= **100 ألف دولار أمريكي** والوكالات الحكومية والمزايدات العامة.
- بعد **تاريخ التغيير** (4 سنوات) → **ترخيص Apache 2.0**.

انظر [الترخيص](../LICENSE) للنص الكامل.

---

_b4n1-boost: المسرع متعدد اللغات. نواة أصلية واحدة وسبعة أدوات تطوير البرامج (SDKs). JSON 3-5x أسرع. الضغط أسرع بحوالي 21 مرة من مستوى gzip 4. برنامج وسيط شفاف. تم البناء باستخدام ❤️ بواسطة B4N1._

