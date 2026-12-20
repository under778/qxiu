[app]
title = 长垣规则vsQ修
package.name = changyuanqxiu
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ogg,wav,ttf
source.include_patterns = lisan.jpg,lisan.png,ziti.ttf,bgm.ogg,bgm.wav,a.ogg,a.wav
version = 0.1
requirements = python3,kivy

orientation = portrait
fullscreen = 0

# --- Android 关键配置（全部放在 [app] 下）---
android.api = 35
android.minapi = 21
android.build_tools_version = 35.0.0
android.ndk = 25b
android.skip_update = True
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
