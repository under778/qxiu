# -*- coding: utf-8 -*-
"""
《长垣规则和Q修到底谁更强？》

"""

import os
import math
import random

from kivy.app import App
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.resources import resource_find
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.graphics import Color, Rectangle
from kivy.metrics import dp, sp


# 一、辅助函数（找资源文件、找字体）


def zhaoziyuan(wenjianming_liebiao):

    for ming in wenjianming_liebiao:
        lujing = resource_find(ming)
        if lujing:
            return lujing
    return None


def zhaoziti():
    lujing = zhaoziyuan(['ziti.ttf'])
    if lujing:
        return lujing
    return 'ziti.ttf'


# ============================================================
# 二、主界面
# ============================================================

class ZhuJiemian(FloatLayout):
    """主界面：背景图 + 大字幕 + 两个按钮 + 背景音乐"""

    def __init__(self, **kwargs):
        super(ZhuJiemian, self).__init__(**kwargs)

        # 一些状态标记
        self.yi_chushihua = False     # 是否已经完成第一次布局
        self.bgm_yinpin = None        # 背景音乐对象
        self.a_yinpin = None          # “长垣规则”音效对象

        # ---------------- 1. 中文字体（所有文字都用 ziti.ttf） ----------------
        self.ziti_lujing = zhaoziti()
        self.ziti_canshu = self.ziti_lujing

        # ---------------- 2. 背景图（强制铺满全屏，可接受拉伸变形） ----------------
        self.beijing_lujing = zhaoziyuan(['lisan.jpg', 'lisan.png'])
        if self.beijing_lujing:
            self.beijing_tu = Image(
                source=self.beijing_lujing,
                allow_stretch=True,          # 允许拉伸
                keep_ratio=False,            # 不保持原始比例 → 强制变形铺满，无黑边
                size_hint=(1, 1),            # 占满父容器的宽和高
                pos_hint={'x': 0, 'y': 0},
            )
            self.add_widget(self.beijing_tu)
        else:
            # 找不到背景图时用深色底，避免一片惨白
            Window.clearcolor = (0.10, 0.10, 0.15, 1)

        # ---------------- 3. 大字幕 ----------------
        self.zimu = Label(
            text='长垣规则和Q修到底谁更强？',
            font_name=self.ziti_canshu,
            font_size=sp(38),            # 字要大
            color=(1, 0, 0, 1),          # 红字
            halign='center',             # 水平居中
            valign='middle',             # 垂直居中
            size_hint=(0.92, 0.32),      # 占屏幕 92% 宽、32% 高
            pos_hint={'center_x': 0.5, 'center_y': 0.72},
        )





        self.add_widget(self.zimu)

        # ---------------- 4. “长垣规则”按钮 ----------------
        self.changyuan_anniu = Button(
            text='长垣规则',
            font_name=self.ziti_canshu,
            font_size=sp(20),
            size_hint=(None, None),      # 不用相对尺寸，方便自由摆放
            size=(dp(130), dp(60)),
            background_normal='',        # 去掉默认贴图，用纯色
            background_color=(1.0, 0.82, 0.20, 1.0),
        )
        self.changyuan_anniu.bind(on_release=self.dian_changyuan)
        self.add_widget(self.changyuan_anniu)

        # ---------------- 5. “Q修”按钮 ----------------
        self.qxiu_anniu = Button(
            text='Q修',
            font_name=self.ziti_canshu,
            font_size=sp(20),
            size_hint=(None, None),
            size=(dp(130), dp(60)),
            background_normal='',
            background_color=(0.30, 0.72, 1.00, 1.0),
        )
        self.qxiu_anniu.bind(on_release=self.dian_qxiu)
        self.add_widget(self.qxiu_anniu)

    # --------------------------------------------------------
    # 背景音乐控制
    # --------------------------------------------------------

    def qidong_bgm(self):
        """
        启动时加载并循环播放背景音乐。
        在 App 的 on_start 里调用，确保界面已经就绪。
        """
        if self.bgm_yinpin is None:
            # 按顺序查找，找到哪个就用哪个
            lujing = zhaoziyuan(['bgm.ogg', 'bgm.wav'])
            if lujing:
                self.bgm_yinpin = SoundLoader.load(lujing)

        if self.bgm_yinpin is not None:
            self.bgm_yinpin.loop = True   # 循环播放
            self.bgm_yinpin.volume = 1    # 正常音量
            self.bgm_yinpin.play()

    def jingyin_bgm(self):
        """
        把背景音乐“暂停”（静音）。

        说明：Kivy 的 Sound 对象没有真正的 pause/resume 接口，
        如果调用 stop() 再 play() 会让音乐从头开始，即“重放”，
        而用户不希望有重放感。

        因此这里采用“静音”方式模拟暂停：
        背景音乐继续播放，但音量设为 0，听不到声音；
        音效结束后把音量恢复到 1 即可。
        这样既不会干扰 a 音效，也没有从头播放的突兀感。
        """
        if self.bgm_yinpin is not None:
            self.bgm_yinpin.volume = 0.5

    def huifu_bgm(self):
        """把背景音乐的音量恢复正常"""
        if self.bgm_yinpin is not None:
            self.bgm_yinpin.volume = 1

    # --------------------------------------------------------
    # 屏幕尺寸变化时的处理
    # --------------------------------------------------------

    def on_size(self, *args):
        """
        窗口/屏幕尺寸发生变化时被调用。
        这里负责：重新计算按钮尺寸、字幕换行宽度、以及第一次的初始摆放。
        """
        # 界面还没建好或者尺寸还不可信时，直接跳过
        if not hasattr(self, 'qxiu_anniu'):
            return
        if self.width < 50 or self.height < 50:
            return

        # 让字幕自动换行：宽度取屏幕宽的 90%，高度取屏幕高的 30%
        self.zimu.text_size = (self.width * 0.90, self.height * 0.30)

        # 重新计算按钮尺寸
        self.gengxin_anniu_chicun()

        if not self.yi_chushihua:
            # 第一次拿到真实屏幕尺寸，摆好初始位置
            self.yi_chushihua = True
            self.chushi_buju()
        else:
            # 之后屏幕变了，保证按钮不会跑出屏幕
            self.baozheng_zai_pingmu_nei()

    def gengxin_anniu_chicun(self):
        """按屏幕比例更新两个按钮的大小"""
        kuan = self.width * 0.36     # 按钮宽度 = 屏幕宽度的 36%
        gao = self.height * 0.11     # 按钮高度 = 屏幕高度的 11%
        self.changyuan_anniu.size = (kuan, gao)
        self.qxiu_anniu.size = (kuan, gao)

    def chushi_buju(self):
        """给两个按钮安排初始位置"""
        kuan, gao = self.qxiu_anniu.size

        # “长垣规则”放在左下方
        self.changyuan_anniu.pos = (
            self.width * 0.30 - kuan / 2,
            self.height * 0.22 - gao / 2,
        )

        # “Q修”放在右下方
        self.qxiu_anniu.pos = (
            self.width * 0.70 - kuan / 2,
            self.height * 0.22 - gao / 2,
        )

        self.baozheng_zai_pingmu_nei()

    def baozheng_zai_pingmu_nei(self):
        """把两个按钮都限制在屏幕范围之内，防止跑出去"""
        for anniu in (self.changyuan_anniu, self.qxiu_anniu):
            kuan, gao = anniu.size
            x, y = anniu.pos
            x = max(0.0, min(x, self.width - kuan))
            y = max(0.0, min(y, self.height - gao))
            anniu.pos = (x, y)


    def dian_changyuan(self, *args):
        """
        点击“长垣规则”按钮：
        播放 a.mp3 / a.wav
        3. a 播放结束后把背景音乐音量恢复正常
        """
        # 1. 静音背景音乐
        self.jingyin_bgm()

        # 2. 加载 a 音频（只加载一次）
        if self.a_yinpin is None:
            lujing = zhaoziyuan(['a.mp3', 'a.wav'])
            if lujing:
                self.a_yinpin = SoundLoader.load(lujing)

        if self.a_yinpin is None:
            # 找不到 a 音频，直接恢复 bgm 音量就行
            self.huifu_bgm()
            return

        # 3. 先解绑，避免手动 stop() 时误触发 on_stop 导致 bgm 提前恢复
        try:
            self.a_yinpin.unbind(on_stop=self.a_jieshu)
        except Exception:
            pass

        # 4. 停止上一次播放，重新开始（避免连点叠音）
        self.a_yinpin.stop()

        # 5. 绑定播放结束回调
        self.a_yinpin.bind(on_stop=self.a_jieshu)

        # 6. 播放
        self.a_yinpin.play()

    def a_jieshu(self, *args):
        """a 自然播放结束后，把背景音乐音量恢复正常"""
        self.huifu_bgm()

    def dian_qxiu(self, *args):
        """点击“Q修”按钮 —— 让按钮随机闪现"""
        self.shanxian()

    def shanxian(self):
        """
        让“Q修”按钮闪现到一个随机的新位置。

        需要同时满足三个条件：
            条件1：闪现距离不小于按钮的长度
            条件2：新位置不能飞出屏幕外
            条件3：新位置不能和“长垣规则”按钮重合
                  （但允许和字幕重合）
        """
        anniu = self.qxiu_anniu               # 要移动的按钮
        lingyige = self.changyuan_anniu       # 不允许重合的另一个按钮

        kuan, gao = anniu.size

        # 按钮左上角坐标允许的最大取值（保证按钮整体在屏幕内）
        zuida_x = max(0.0, self.width - kuan)
        zuida_y = max(0.0, self.height - gao)

        jiu_x, jiu_y = anniu.pos              # 当前位置
        xin_x, xin_y = jiu_x, jiu_y           # 新位置（默认原地）

        # 最多尝试 500 次，随机找一个合法的新位置
        for _ in range(500):
            houxuan_x = random.uniform(0.0, zuida_x)
            houxuan_y = random.uniform(0.0, zuida_y)

            # ---- 条件1：闪现距离不小于按钮的长度 ----
            # 用新旧位置中心点之间的直线距离来衡量
            jvli = math.hypot(houxuan_x - jiu_x, houxuan_y - jiu_y)
            if jvli < kuan:
                continue

            # ---- 条件3：不能和“长垣规则”按钮重合 ----
            if self.juxing_zhongdie(
                houxuan_x, houxuan_y, kuan, gao,
                lingyige.x, lingyige.y, lingyige.width, lingyige.height
            ):
                continue

            # 条件都满足，采用这个位置
            xin_x, xin_y = houxuan_x, houxuan_y
            break

        # 更新按钮位置，完成“闪现”
        anniu.pos = (xin_x, xin_y)

    @staticmethod
    def juxing_zhongdie(x1, y1, kuan1, gao1, x2, y2, kuan2, gao2):
        """
        判断两个矩形是否重叠。
        只是边界相接不算重叠，只有真正压在一起才算。
        """
        # 水平方向完全错开 → 不重叠
        if x1 + kuan1 <= x2 or x2 + kuan2 <= x1:
            return False
        # 垂直方向完全错开 → 不重叠
        if y1 + gao1 <= y2 or y2 + gao2 <= y1:
            return False
        # 否则两个方向都有交集 → 重叠
        return True


# ============================================================
# 三、程序入口
# ============================================================

class ChangyuanApp(App):
    """应用程序类"""

    def build(self):
        # 设置窗口标题
        self.title = '长垣规则和Q修到底谁更强？'

        # 默认黑底
        Window.clearcolor = (0, 0, 0, 1)

        # 返回主界面作为根控件
        return ZhuJiemian()

    def on_start(self):
        # 界面准备好之后，启动背景音乐
        self.root.qidong_bgm()


if __name__ == '__main__':
    ChangyuanApp().run()
