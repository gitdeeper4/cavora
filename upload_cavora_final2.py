import requests
import hashlib
import os

TOKEN = "pypi-AgEIcHlwaS5vcmcCJDdhMGE3MDBiLTQyMDMtNDliNC1iNjkyLTk5MTcxMDgyZmJlOAACKlszLCJlZjQ3ZDllOS04YmU5LTQ2OWMtYWQ0OC0wODRhZTg4YzZjMTUiXQAABiBZkF4qPVm3_cfiwhHvmPMzio8cLuuYAuiRlhO4S0_ckg"

# قراءة الوصف
with open("DESCRIPTION.md", "r", encoding="utf-8") as f:
    description = f.read()

print("📤 رفع cavora-3.0.0 إلى PyPI...")
print("=" * 50)

for file_info in [
    ("dist/cavora-3.0.0-py2.py3-none-any.whl", "bdist_wheel", "py3"),
    ("dist/cavora-3.0.0.tar.gz", "sdist", "source")
]:
    filepath, filetype, pyversion = file_info
    filename = os.path.basename(filepath)
    
    print(f"\n📦 {filename}")
    
    with open(filepath, 'rb') as f:
        content = f.read()
        md5 = hashlib.md5(content).hexdigest()
        sha256 = hashlib.sha256(content).hexdigest()
    
    data = {
        ':action': 'file_upload',
        'metadata_version': '2.1',
        'name': 'cavora',
        'version': '3.0.0',
        'description': description,
        'description_content_type': 'text/markdown',
        'filetype': filetype,
        'pyversion': pyversion,
        'md5_digest': md5,
        'sha256_digest': sha256,
        'author': 'Samir Baladi',
        'author_email': 'gitdeeper@gmail.com',
        'license': 'CC BY 4.0',
        'keywords': 'cave,karst,hydrology,stability,speleology',
        'home_page': 'https://gitlab.com/gitdeeper4/cavova',
        'project_urls': 'Homepage,https://cavora.netlify.app,Source,https://gitlab.com/gitdeeper4/cavova',
    }
    
    with open(filepath, 'rb') as f:
        response = requests.post(
            'https://upload.pypi.org/legacy/',
            files={'content': (filename, f)},
            data=data,
            auth=('__token__', TOKEN),
            timeout=30
        )
    
    print(f"الحالة: {response.status_code}")
    if response.status_code == 200:
        print("✅ نجاح!")
    else:
        print(f"❌ خطأ: {response.text[:200]}")

print("\n🎉 تم الانتهاء!")
print("🔗 https://pypi.org/project/cavora/3.0.0/")
