[app]
title = 长垣规则vsQ修
package.name = changyuanqxiu
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ogg,wav,ttf
source.include_patterns = lisan.jpg,lisan.png,ziti.ttf,bgm.ogg,bgm.wav,a.ogg,a.wav

version = 0.1
requirements = python3==3.10.14, hostpython3==3.10.14, kivy==2.3.1

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True
android.archs = arm64-v8a

p4a.source_dir = /home/runner/p4a

log_level = 2
