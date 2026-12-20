[app]
# ========== 应用基本信息 ==========
title = 长垣规则vsQ修
package.name = changyuanqxiu
package.domain = org.example

# ========== 源码目录与资源文件 ==========
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ogg,wav,ttf
source.include_patterns = lisan.jpg,lisan.png,ziti.ttf,bgm.ogg,bgm.wav,a.ogg,a.wav

# ========== 版本与依赖 ==========
# 关键：固定 Python 3.12.7，避免 Buildozer 用 3.14 与 Kivy 2.3.1 冲突
# 如果你更想用 3.13.9，把两处的 3.12.7 都改成 3.13.9 即可
version = 0.1
requirements = python3==3.12.7, hostpython3==3.12.7, kivy==2.3.1

# ========== 屏幕与显示 ==========
orientation = portrait
fullscreen = 0

# ========== Android 配置（全部在 [app] 节下） ==========
android.api = 34
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a

# ========== 日志级别 ==========
log_level = 2
