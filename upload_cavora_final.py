import requests
import hashlib
import os
from pathlib import Path

TOKEN = "pypi-AgEIcHlwaS5vcmcCJDU1ZWNmMmUwLWE4NGUtNDYyZS1hYzY1LTE3M2QwZTMxNGMyMwACKlszLCJlZjQ3ZDllOS04YmU5LTQ2OWMtYWQ0OC0wODRhZTg4YzZjMTUiXQAABiCt0SR8PPPMEQEHWMSjvTPGfrncRynVuL_a5G8NAfVsmw"

# قراءة الوصف من الملف
with open("DESCRIPTION.md", "r", encoding="utf-8") as f:
    description = f.read()

# قائمة الملفات للرفع
files_to_upload = [
    {
        "path": "dist/cavora-3.0.0-py2.py3-none-any.whl",
        "name": "cavora",
        "version": "3.0.0",
        "filetype": "bdist_wheel",
        "pyversion": "py3"
    },
    {
        "path": "dist/cavora-3.0.0.tar.gz",
        "name": "cavora",
        "version": "3.0.0",
        "filetype": "sdist",
        "pyversion": "source"
    }
]

for file_info in files_to_upload:
    filepath = file_info["path"]
    filename = os.path.basename(filepath)
    
    print(f"\n📤 رفع {filename}...")
    
    if not os.path.exists(filepath):
        print(f"❌ الملف غير موجود: {filepath}")
        continue
    
    with open(filepath, 'rb') as f:
        content = f.read()
    
    # البيانات الأساسية - PyPI يقبل الرفع المباشر
    data = {
        ':action': 'file_upload',
        'metadata_version': '2.1',
        'name': file_info["name"],
        'version': file_info["version"],
        'description': description,
        'filetype': file_info["filetype"],
        'pyversion': file_info["pyversion"],
        'md5_digest': hashlib.md5(content).hexdigest(),
        'sha256_digest': hashlib.sha256(content).hexdigest(),
        # معلومات إضافية
        'author': 'Samir Baladi',
        'author_email': 'gitdeeper@gmail.com',
        'license': 'CC BY 4.0',
        'platform': 'any',
        'requires_python': '>=3.8',
        'keywords': 'cave,karst,hydrology,stability,speleology',
        'home_page': 'https://gitlab.com/gitdeeper4/cavova',
        'project_urls': 'Homepage,https://cavora.netlify.app,Documentation,https://gitlab.com/gitdeeper4/cavova/-/wikis/home,Source,https://gitlab.com/gitdeeper4/cavova',
    }
    
    with open(filepath, 'rb') as f:
        response = requests.post(
            'https://upload.pypi.org/legacy/',
            files={'content': (filename, f)},
            data=data,
            auth=('__token__', TOKEN),
            timeout=30
        )
    
    print(f"📊 الحالة: {response.status_code}")
    
    if response.status_code == 200:
        print(f"✅ ✅ ✅ تم رفع {filename} بنجاح!")
        print(f"📦 المشروع متاح على: https://pypi.org/project/cavora/")
    elif response.status_code == 400 and "already exists" in response.text:
        print(f"ℹ️ الملف {filename} موجود مسبقاً")
        print("🔗 https://pypi.org/project/cavora/")
    else:
        print(f"❌ خطأ: {response.text[:200]}")

print("\n🎉 تم الانتهاء!")
print("🔗 https://pypi.org/project/cavora/3.0.0/")
