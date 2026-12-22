#!/usr/bin/env python3
"""Writes the short search-entry guide pages (6 topics x EN/KO/JA).

Run after editing the text below:  python3 scripts/build-guides.py

Every preset value quoted here comes from the plugin's factory presets
(DjentForge Source/core/Presets.cpp) and parameter defaults (Source/core/Layout.cpp).
"""
import json
import os

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
U = 'https://brianshin2004-cpu.github.io/djentforge-site/'
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSdwg-X4hwD-KwNSH4zZxJXSldKyKd4-feq1Jh0TXqrX9aZCug/viewform'
CSS_V = '3.9.1-7'
DATE = '2026-12-20'
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M6 4h10.5C24 4 28 9.4 28 16s-4 12-11.5 12H6z" fill="none" '
        'stroke="currentColor" stroke-width="2.6"/><path d="M11 10v12M15.5 10v12M20 13v6" stroke="currentColor" '
        'stroke-width="2.6" stroke-linecap="round"/></svg>')

# path of each topic in each language (relative to the site root)
PATHS = {
    'mac':  {'en': 'notes/djent-tone-on-mac/',          'ko': 'ko/notes/mac-djent-tone/',  'ja': 'ja/notes/mac-djent-tone/'},
    'ers':  {'en': 'notes/8-9-string-guitar-tone/',     'ko': 'ko/notes/8-9-string-tone/', 'ja': 'ja/notes/8-9-string-tone/'},
    'gate': {'en': 'notes/djent-noise-gate-settings/',  'ko': 'ko/notes/djent-noise-gate/', 'ja': 'ja/notes/djent-noise-gate/'},
    'od':   {'en': 'notes/overdrive-settings/',         'ko': 'ko/notes/overdrive-settings/', 'ja': 'ja/notes/overdrive-settings/'},
    'comp': {'en': 'notes/guitar-compressor-settings/', 'ko': 'ko/notes/compressor-settings/', 'ja': 'ja/notes/compressor-settings/'},
    'gatehow': {'en': 'notes/how-a-noise-gate-works/', 'ko': 'ko/notes/noise-gate-principle/', 'ja': 'ja/notes/noise-gate-principle/'},
}

# topics published on a later day than DATE
TOPIC_DATE = {'od': ('2026-12-22', {'en': 'December 22, 2026', 'ko': '2026년 12월 22일', 'ja': '2026年12月22日'}),
              'comp': ('2026-12-22', {'en': 'December 22, 2026', 'ko': '2026년 12월 22일', 'ja': '2026年12月22日'}),
              'gatehow': ('2026-12-22', {'en': 'December 22, 2026', 'ko': '2026년 12월 22일', 'ja': '2026年12月22日'})}

UI = {
    'en': {'home': '', 'nav': [('#features', 'Features'), ('#sound', 'Sound')], 'notes': ('notes/', 'Guides & notes'),
           'dl': 'Download', 'crumb': 'Guides', 'date': 'December 20, 2026', 'tldr': 'Short version',
           'cta': 'DjentForge is a djent and modern metal amp sim plugin. The beta is free through December 27, 2026: AU, VST3 and standalone on Mac (Apple Silicon and Intel), VST3 and standalone on Windows 10/11. Send feedback during the beta and you get a permanent license.',
           'cta_dl': 'Get the free beta', 'cta_form': 'Beta sign-up · feedback', 'foot': 'Djent and modern metal amp sim plugin',
           'related': 'More guides'},
    'ko': {'home': 'ko/', 'nav': [('#features', '기능'), ('#sound', '사운드')], 'notes': ('notes/', 'Tech notes'),
           'dl': '다운로드', 'crumb': '가이드', 'date': '2026년 12월 20일', 'tldr': '요약',
           'cta': 'DjentForge는 젠트·모던 메탈용 기타 앰프 플러그인입니다. 2026년 12월 27일까지 무료 베타이고, Mac(AU · VST3 · 단독 실행, Apple Silicon · Intel)과 Windows 10/11(VST3 · 단독 실행)에서 쓸 수 있습니다. 기간 안에 피드백을 보내 주시면 영구 라이선스를 드립니다.',
           'cta_dl': '무료 베타 받기', 'cta_form': '베타 신청 · 피드백', 'foot': '젠트·모던 메탈용 기타 앰프 플러그인',
           'related': '다른 가이드'},
    'ja': {'home': 'ja/', 'nav': [], 'notes': ('notes/', 'Tech notes'),
           'dl': 'ダウンロード', 'crumb': '音作りガイド', 'date': '2026年12月20日', 'tldr': '要点',
           'cta': 'DjentForgeはジェント／モダンメタル用のギターアンプシミュレーター プラグインです。2026年12月27日まで無料ベータで、Mac（AU · VST3 · スタンドアロン、Apple Silicon · Intel）とWindows 10/11（VST3 · スタンドアロン）で使えます。期間中にフィードバックを送ってくれた方には永久ライセンスを差し上げます。',
           'cta_dl': '無料ベータをダウンロード', 'cta_form': 'ベータ申し込み・フィードバック', 'foot': 'ジェント／モダンメタル用ギターアンプシミュレーター',
           'related': 'ほかのガイド'},
}

# ---------------------------------------------------------------- page text
P = {}

P[('mac', 'en')] = dict(
    title='Djent Tone on Mac: Logic Pro and GarageBand Amp Sim Setup | DjentForge',
    desc='How to get a djent tone on a Mac: install a free amp sim plugin, put it on a Logic Pro or GarageBand track, set the input and buffer, and pick a starting preset.',
    h1='Djent tone on Mac: Logic Pro and GarageBand setup',
    about=['djent tone', 'Logic Pro', 'GarageBand', 'amp sim plugin', 'Mac'],
    tldr=['Install the plugin, then add it to an audio track as an Audio Unit: <b>Audio Units → DjentForge → DjentForge</b>.',
          'Record the guitar into the interface\'s instrument (Hi-Z) input with peaks around −12 to −6&nbsp;dBFS.',
          'Use a small buffer (128 samples or less) while you play, a larger one when you mix.',
          'Start from the <b>Modern Djent Rhythm</b> preset, or <b>Thall 8-String</b> on an 8-string.'],
    body='''
  <h2>1. Install</h2>
  <p>The Mac installer puts three things on your system:</p>
  <ul>
    <li>the Audio Unit at <code>/Library/Audio/Plug-Ins/Components/DjentForge.component</code> (Logic Pro and GarageBand use this one)</li>
    <li>the VST3 at <code>/Library/Audio/Plug-Ins/VST3/DjentForge.vst3</code> (for other DAWs)</li>
    <li>a standalone app in <code>/Applications</code>, if you just want to play without a DAW</li>
  </ul>
  <p>It runs on macOS 11 or later, on Apple Silicon and Intel. If your DAW was open during the install, quit and reopen it so it scans the new plugin.</p>

  <h2>2. Put it on a track</h2>
  <p><b>Logic Pro:</b> create an audio track, set its input to the interface input your guitar is plugged into, and turn on input monitoring on the track. Click an empty Audio FX slot and choose <b>Audio Units → DjentForge → DjentForge</b>.</p>
  <p><b>GarageBand:</b> create an audio track for a microphone or line input, open Smart Controls, and add the plugin in the Plug-ins area from <b>Audio Units → DjentForge</b>.</p>
  <p>Put the amp sim first on the track, before any other effects. A DI with EQ or compression already in front of it changes how the gate and amp react.</p>

  <h2>3. Input level and the right input</h2>
  <p>Record dry and leave headroom: peaks around −12 to −6&nbsp;dBFS on the track are fine. A clipped DI sounds harsh through every amp sim and can't be fixed later.</p>
  <p>If you hear the guitar on one side only, or not at all, it's usually a mono guitar on one side of a stereo input. Set <b>Input</b> in DjentForge's GLOBAL bar to <b>Auto</b> (the default since 3.9): it follows whichever input carries the guitar.</p>

  <h2>4. Buffer size and CPU</h2>
  <p>The delay you feel while playing comes mostly from the DAW's audio buffer. In Logic Pro, set the I/O buffer size in the audio settings to 128 samples or less while you record, and raise it for mixing.</p>
  <p>If the CPU meter climbs, lower <b>Quality</b> in the GLOBAL bar from High 4x to Normal 2x or Eco 1x while tracking, and set it back up before you bounce.</p>

  <h2>5. Pick a starting preset</h2>
  <table>
    <tr><th>Preset</th><th>Start here if</th></tr>
    <tr><td>Modern Djent Rhythm</td><td>you play a 6- or 7-string and want a tight modern rhythm tone (the default patch)</td></tr>
    <tr><td>Seven-String Chug</td><td>you want a looser, bigger low end on a 7-string</td></tr>
    <tr><td>Thall 8-String</td><td>you play an 8- or 9-string (see the <a href="../8-9-string-guitar-tone/">8- and 9-string guide</a>)</td></tr>
    <tr><td>Tight &amp; Dry (DI Monitor)</td><td>you want a dry, close sound to monitor while recording</td></tr>
  </table>
  <p>Then follow the <a href="../tight-djent-rhythm-tone/">tight djent rhythm tone checklist</a> for gate, boost, gain, cab and EQ.</p>

  <h2>6. Before you bounce</h2>
  <ul>
    <li>Set Quality back to High if you lowered it.</li>
    <li>Check the output meter: the plugin's output limiter should not be working on every note.</li>
    <li>Compare against a mix you like at the same loudness. Louder always sounds better, so match levels first.</li>
  </ul>
''')

P[('mac', 'ko')] = dict(
    title='맥에서 젠트 톤 만들기: 로직·개러지밴드 앰프 플러그인 세팅 | DjentForge',
    desc='맥에서 젠트 톤을 만드는 순서. 무료 앰프 플러그인 설치, 로직 프로·개러지밴드 트랙에 넣기, 입력 레벨과 버퍼 설정, 시작 프리셋 고르기까지 정리했습니다.',
    h1='맥에서 젠트 톤 만들기: 로직 프로·개러지밴드 세팅',
    about=['젠트 톤', '로직 프로', '개러지밴드', '기타 앰프 플러그인', '맥'],
    tldr=['설치한 뒤 오디오 트랙에 Audio Unit으로 넣습니다: <b>Audio Units → DjentForge → DjentForge</b>.',
          '기타는 인터페이스의 악기(Hi-Z) 입력으로, 피크가 −12 ~ −6&nbsp;dBFS 정도가 되게 녹음합니다.',
          '연주할 때는 버퍼를 128샘플 이하로, 믹스할 때는 크게 둡니다.',
          '6·7현은 <b>Modern Djent Rhythm</b>, 8현은 <b>Thall 8-String</b> 프리셋에서 시작하세요.'],
    body='''
  <h2>1. 설치</h2>
  <p>맥 설치 파일은 세 가지를 설치합니다.</p>
  <ul>
    <li>Audio Unit: <code>/Library/Audio/Plug-Ins/Components/DjentForge.component</code> (로직 프로와 개러지밴드는 이걸 씁니다)</li>
    <li>VST3: <code>/Library/Audio/Plug-Ins/VST3/DjentForge.vst3</code> (다른 DAW용)</li>
    <li>단독 실행 앱: <code>/Applications</code> (DAW 없이 연주만 할 때)</li>
  </ul>
  <p>macOS 11 이상, Apple Silicon과 Intel에서 돌아갑니다. 설치하는 동안 DAW가 켜져 있었다면 껐다가 다시 열어야 새 플러그인을 찾습니다.</p>

  <h2>2. 트랙에 넣기</h2>
  <p><b>로직 프로:</b> 오디오 트랙을 만들고, 입력을 기타가 꽂힌 인터페이스 입력으로 고른 뒤 트랙의 입력 모니터링을 켭니다. 비어 있는 Audio FX 슬롯을 누르고 <b>Audio Units → DjentForge → DjentForge</b>를 고릅니다.</p>
  <p><b>개러지밴드:</b> 마이크·라인 입력용 오디오 트랙을 만들고, 스마트 컨트롤의 플러그인 영역에서 <b>Audio Units → DjentForge</b>를 넣습니다.</p>
  <p>앰프 플러그인은 트랙의 맨 앞에 둡니다. 앞에 EQ나 컴프레서가 있으면 게이트와 앰프가 반응하는 방식이 달라집니다.</p>

  <h2>3. 입력 레벨과 입력 선택</h2>
  <p>이펙트 없이 녹음하고 여유를 남기세요. 트랙에서 피크가 −12 ~ −6&nbsp;dBFS면 충분합니다. 찢어진(클리핑된) DI는 어떤 앰프 시뮬을 써도 거칠게 들리고 나중에 고칠 수 없습니다.</p>
  <p>기타 소리가 한쪽에서만 나거나 안 나면, 보통 모노 기타가 스테레오 입력의 한쪽에만 들어온 경우입니다. DjentForge 하단 GLOBAL의 <b>Input</b>을 <b>Auto</b>(3.9부터 기본값)로 두면 기타가 들어오는 입력을 따라갑니다.</p>

  <h2>4. 버퍼와 CPU</h2>
  <p>연주할 때 느끼는 지연은 대부분 DAW의 오디오 버퍼에서 생깁니다. 로직 프로에서는 오디오 설정의 I/O 버퍼 크기를 녹음할 때 128샘플 이하로, 믹스할 때는 크게 두세요.</p>
  <p>CPU가 높게 올라가면 GLOBAL의 <b>Quality</b>를 High 4x에서 Normal 2x나 Eco 1x로 낮춰 녹음하고, 바운스 전에 다시 올리면 됩니다.</p>

  <h2>5. 시작 프리셋 고르기</h2>
  <table>
    <tr><th>프리셋</th><th>이럴 때</th></tr>
    <tr><td>Modern Djent Rhythm</td><td>6·7현으로 타이트한 모던 리듬 톤을 원할 때 (기본 패치)</td></tr>
    <tr><td>Seven-String Chug</td><td>7현에서 저음을 조금 더 크고 풍성하게</td></tr>
    <tr><td>Thall 8-String</td><td>8현·9현을 칠 때 (<a href="../8-9-string-tone/">8현·9현 톤 세팅</a> 참고)</td></tr>
    <tr><td>Tight &amp; Dry (DI Monitor)</td><td>녹음하면서 모니터할 건조하고 가까운 소리</td></tr>
  </table>
  <p>그다음 <a href="../djent-tone-guide/">젠트 톤 7단계 체크리스트</a>대로 게이트, 부스트, 게인, 캐비닛, EQ를 맞추세요.</p>

  <h2>6. 바운스 전에</h2>
  <ul>
    <li>Quality를 낮췄다면 High로 되돌립니다.</li>
    <li>출력 미터를 봅니다. 플러그인의 출력 리미터가 매 음마다 걸리고 있으면 안 됩니다.</li>
    <li>좋아하는 믹스와 같은 크기로 맞춰 비교합니다. 소리가 크면 무조건 좋게 들리니 레벨부터 맞추세요.</li>
  </ul>
''')

P[('mac', 'ja')] = dict(
    title='Macでジェントの音作り：Logic Pro・GarageBandのアンプシミュ設定 | DjentForge',
    desc='Macでジェントのトーンを作る手順。無料アンプシミュ プラグインのインストール、Logic Pro・GarageBandのトラックへの挿し方、入力レベルとバッファ、最初のプリセット選びまで。',
    h1='Macでジェントの音作り：Logic Pro・GarageBandの設定',
    about=['ジェント 音作り', 'Logic Pro', 'GarageBand', 'アンプシミュレーター', 'Mac'],
    tldr=['インストール後、オーディオトラックにAudio Unitとして挿します：<b>Audio Units → DjentForge → DjentForge</b>。',
          'ギターはインターフェースの楽器（Hi-Z）入力へ。ピークが−12〜−6&nbsp;dBFSくらいになるように録ります。',
          '弾くときはバッファを128サンプル以下、ミックスでは大きめに。',
          '6・7弦は<b>Modern Djent Rhythm</b>、8弦は<b>Thall 8-String</b>から始めましょう。'],
    body='''
  <h2>1. インストール</h2>
  <p>Mac用インストーラーは次の3つを入れます。</p>
  <ul>
    <li>Audio Unit：<code>/Library/Audio/Plug-Ins/Components/DjentForge.component</code>（Logic ProとGarageBandはこれを使います）</li>
    <li>VST3：<code>/Library/Audio/Plug-Ins/VST3/DjentForge.vst3</code>（ほかのDAW用）</li>
    <li>スタンドアロンアプリ：<code>/Applications</code>（DAWなしで弾くとき）</li>
  </ul>
  <p>macOS 11以降、Apple SiliconとIntelで動きます。インストール中にDAWを開いていた場合は、一度終了して開き直すと新しいプラグインが読み込まれます。</p>

  <h2>2. トラックに挿す</h2>
  <p><b>Logic Pro：</b>オーディオトラックを作り、入力をギターをつないだインターフェースの入力にして、トラックの入力モニタリングをオンにします。空いているAudio FXスロットをクリックし、<b>Audio Units → DjentForge → DjentForge</b>を選びます。</p>
  <p><b>GarageBand：</b>マイク／ライン入力用のオーディオトラックを作り、スマートコントロールのプラグイン欄で<b>Audio Units → DjentForge</b>を追加します。</p>
  <p>アンプシミュはトラックの一番最初に置きます。前にEQやコンプがあると、ゲートとアンプの反応が変わります。</p>

  <h2>3. 入力レベルと入力の選択</h2>
  <p>エフェクトなしで、余裕を残して録りましょう。トラック上でピークが−12〜−6&nbsp;dBFSなら十分です。クリップしたDIはどのアンプシミュでも荒く聞こえ、あとから直せません。</p>
  <p>片側からしか音が出ない、または音が出ないときは、モノラルのギターがステレオ入力の片側だけに入っていることがほとんどです。DjentForge下部のGLOBALにある<b>Input</b>を<b>Auto</b>（3.9からの初期値）にすると、ギターが入っている入力に自動で合わせます。</p>

  <h2>4. バッファとCPU</h2>
  <p>弾いていて感じる遅れは、ほとんどがDAWのオーディオバッファから来ます。Logic Proではオーディオ設定のI/Oバッファサイズを、録音中は128サンプル以下、ミックスでは大きめにしましょう。</p>
  <p>CPUが高いときは、GLOBALの<b>Quality</b>をHigh 4xからNormal 2xかEco 1xに下げて録り、バウンス前に戻します。</p>

  <h2>5. 最初のプリセット</h2>
  <table>
    <tr><th>プリセット</th><th>こんなとき</th></tr>
    <tr><td>Modern Djent Rhythm</td><td>6・7弦でタイトなモダンのリズムトーン（初期パッチ）</td></tr>
    <tr><td>Seven-String Chug</td><td>7弦で低音を少し大きく太く</td></tr>
    <tr><td>Thall 8-String</td><td>8弦・9弦を弾くとき（<a href="../8-9-string-tone/">8弦・9弦の音作り</a>を参照）</td></tr>
    <tr><td>Tight &amp; Dry (DI Monitor)</td><td>録音中にモニターする乾いた近い音</td></tr>
  </table>
  <p>そのあとは<a href="../djent-tone-guide/">ジェントの音作り7ステップ</a>の順で、ゲート、ブースト、ゲイン、キャビ、EQを合わせます。</p>

  <h2>6. バウンスの前に</h2>
  <ul>
    <li>Qualityを下げていたらHighに戻します。</li>
    <li>出力メーターを確認します。プラグインの出力リミッターが毎回かかっているのはよくありません。</li>
    <li>好きなミックスと同じ音量にそろえて比べます。大きい音は必ず良く聞こえるので、まず音量を合わせましょう。</li>
  </ul>
''')

THALL_ROWS = [
    # (control, factory default, Thall 8-String)
    ('Boost Tight', '450 Hz', '650 Hz'),
    ('Boost Mid Hump', '5.0 dB', '6.0 dB'),
    ('Gain', '6.5', '7.6'),
    ('Gain Stages', '3 Stage', '4 Stage'),
    ('Tight (amp)', '110 Hz', '140 Hz'),
    ('Bass', '5.0', '4.2'),
    ('Mid', '6.0', '7.0'),
    ('Mid Freq', '700 Hz', '850 Hz'),
    ('Treble', '6.0', '5.5'),
    ('Resonance / Freq', '6.0 / 85 Hz', '6.5 / 70 Hz'),
    ('Gate Threshold', '−58 dB', '−52 dB'),
    ('Gate Release', '45 ms', '30 ms'),
    ('Gate Key HPF', '90 Hz', '70 Hz'),
    ('EQ Low Cut', '40 Hz', '45 Hz'),
    ('EQ 63 / 500 / 2k', '0 / 0 / 0 dB', '−2 / −2.5 / +1.5 dB'),
    ('Cab Thump / Freq', '5.5 dB / 95 Hz', '5.0 dB / 80 Hz'),
]


def thall_table(h):
    rows = ''.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % r for r in THALL_ROWS)
    return '<div class="tbl"><table>\n    <tr><th>%s</th><th>%s</th><th>Thall 8-String</th></tr>\n    %s\n  </table></div>' % (h[0], h[1], rows)


P[('ers', 'en')] = dict(
    title='8-String and 9-String Guitar Tone Settings for Djent | DjentForge',
    desc='Keep the low strings of an 8- or 9-string tight: boost Tight, amp Tight, gate key filter, low cut and mids, with the real settings of a free djent preset.',
    h1='8- and 9-string guitar tone settings',
    about=['8 string guitar tone', '9 string guitar', 'djent tone', 'extended range guitar', 'amp sim plugin'],
    tldr=['The low F♯ of an 8-string is about 46&nbsp;Hz, the low C♯ of a 9-string about 35&nbsp;Hz. Distorted at full level, notes that low turn to mud.',
          'Cut low end <i>before</i> the amp (boost Tight, amp Tight) instead of turning the bass down after it.',
          'Let the gate hear the low string (a lower key filter), and keep the low cut under the lowest note.',
          'The <b>Thall 8-String</b> preset does all of this. Its exact values are in the table below.'],
    body='''
  <h2>Why low strings get muddy</h2>
  <p>Distortion doesn't just add harmonics to each note. It also mixes notes and low-end energy together, and the lower and louder the input, the more the result smears. On a 6-string the low E is about 82&nbsp;Hz. An 8-string's low F♯ is about 46&nbsp;Hz and a 9-string's low C♯ about 35&nbsp;Hz, so far more of the signal hitting the amp is sub-bass.</p>
  <p>That's why "less bass on the amp" rarely fixes it: the mud is already made. The fix is to send less low end <i>into</i> the gain.</p>

  <h2>1. Tighten before the amp</h2>
  <ul>
    <li><b>Boost Tight</b> (Precision Boost) cuts the low end that goes into the amp. Thall 8-String sets it to 650&nbsp;Hz, up from 450&nbsp;Hz.</li>
    <li><b>Tight</b> on the amp does the same inside the preamp: 140&nbsp;Hz instead of 110&nbsp;Hz.</li>
    <li>Raise these until the low notes stop flubbing on fast palm mutes, then stop. Too far and the riff loses weight.</li>
  </ul>

  <h2>2. Put the weight back after the gain</h2>
  <p>The low end you cut before the amp comes back after it, where it no longer muddies the distortion: Resonance in the power amp (Thall: 6.5 at 70&nbsp;Hz) and Cab Thump (5.0&nbsp;dB at 80&nbsp;Hz). Both are tuned lower than the defaults to suit the lower strings.</p>

  <h2>3. Mids: where the note lives</h2>
  <p>On a low string you hear the pitch mostly from its upper harmonics. Thall 8-String raises Mid to 7.0 and moves Mid Freq up to 850&nbsp;Hz, and cuts 2.5&nbsp;dB at 500&nbsp;Hz on the EQ to keep the low mids from building up.</p>
  <p>A variation used on a slower, heavier riff: starting from Thall 8-String, Gain down to 5.1, Bass 8.1, Mid 8.6, Mid Freq down to 500&nbsp;Hz, Treble 4.1 and Boost Tone 4.3. Less gain and more low mids, with the tightening before the amp left as it was.</p>

  <h2>4. Gate: let it hear the low string</h2>
  <p>The gate listens through its own key filter. Thall 8-String lowers <b>Gate Key HPF</b> to 70&nbsp;Hz so the gate hears more of a low note and doesn't close on a held chug. It also uses a higher threshold (−52&nbsp;dB) and a shorter release (30&nbsp;ms) for hard stops. More in the <a href="../djent-noise-gate-settings/">noise gate guide</a>.</p>

  <h2>5. Low cut: under the lowest note</h2>
  <p>Thall 8-String's EQ Low Cut sits at 45&nbsp;Hz, just under an 8-string's low F♯ (about 46&nbsp;Hz). On a 9-string tuned to low C♯ (about 35&nbsp;Hz), try lowering it to around 30&nbsp;Hz, or leave it and let the bass guitar carry that octave in the mix.</p>

  <h2>6. Tune it</h2>
  <p>The built-in tuner reads down to a 9-string's low C♯1 (about 34.6&nbsp;Hz). A slightly flat low string sounds like mud even with perfect settings.</p>

  <h2>The Thall 8-String preset, value by value</h2>
  @@THALL@@
  <p>Everything not listed is the factory default.</p>
''')

P[('ers', 'ko')] = dict(
    title='8현·9현 기타 톤 세팅: 저음이 뭉개지지 않게 (젠트) | DjentForge',
    desc='8현·9현 기타의 저음을 타이트하게 잡는 세팅. 부스트 Tight, 앰프 Tight, 게이트 키 필터, 로우 컷, 미드를 무료 젠트 프리셋의 실제 값과 함께 정리했습니다.',
    h1='8현·9현 기타 톤 세팅: 저음이 뭉개지지 않게',
    about=['8현 기타 톤', '9현 기타', '젠트 톤', '확장음역 기타', '기타 앰프 플러그인'],
    tldr=['8현의 가장 낮은 F♯은 약 46&nbsp;Hz, 9현의 C♯은 약 35&nbsp;Hz입니다. 이렇게 낮은 음을 크게 찌그러뜨리면 뭉개집니다.',
          '앰프 뒤에서 베이스를 줄이기보다, 앰프 <i>앞에서</i> 저음을 자르세요 (부스트 Tight, 앰프 Tight).',
          '게이트가 낮은 줄을 잘 듣게 키 필터를 낮추고, 로우 컷은 가장 낮은 음보다 아래에 둡니다.',
          '<b>Thall 8-String</b> 프리셋이 이걸 다 해 둔 세팅입니다. 정확한 값은 아래 표에 있습니다.'],
    body='''
  <h2>낮은 줄이 뭉개지는 이유</h2>
  <p>디스토션은 음마다 배음을 더할 뿐 아니라 여러 음과 저음 에너지를 서로 섞습니다. 입력이 낮고 클수록 결과가 더 번집니다. 6현의 가장 낮은 E는 약 82&nbsp;Hz인데, 8현의 F♯은 약 46&nbsp;Hz, 9현의 C♯은 약 35&nbsp;Hz라서 앰프에 들어가는 신호 중 초저역이 훨씬 많습니다.</p>
  <p>그래서 "앰프 베이스를 줄이기"로는 잘 안 고쳐집니다. 뭉개짐은 이미 만들어졌기 때문입니다. 게인 <i>앞으로</i> 들어가는 저음을 줄여야 합니다.</p>

  <h2>1. 앰프 앞에서 조이기</h2>
  <ul>
    <li><b>Boost Tight</b>(프리시전 부스트)는 앰프로 들어가는 소리의 저음을 깎습니다. Thall 8-String은 기본 450&nbsp;Hz에서 650&nbsp;Hz로 올렸습니다.</li>
    <li>앰프의 <b>Tight</b>도 프리앰프 안에서 같은 일을 합니다: 110&nbsp;Hz 대신 140&nbsp;Hz.</li>
    <li>빠른 팜뮤트에서 낮은 음이 퍼지지 않을 때까지만 올리세요. 너무 올리면 리프가 가벼워집니다.</li>
  </ul>

  <h2>2. 무게감은 게인 뒤에서 되돌리기</h2>
  <p>앰프 앞에서 자른 저음은 디스토션을 흐리지 않는 앰프 뒤에서 되돌립니다. 파워 앰프의 Resonance(Thall: 70&nbsp;Hz에서 6.5)와 Cab Thump(80&nbsp;Hz에서 5.0&nbsp;dB)입니다. 둘 다 낮은 줄에 맞게 기본값보다 낮은 주파수에 맞췄습니다.</p>

  <h2>3. 미드: 음이 들리는 곳</h2>
  <p>낮은 줄은 음정을 주로 위쪽 배음으로 듣습니다. Thall 8-String은 Mid를 7.0으로 올리고 Mid Freq를 850&nbsp;Hz로 옮겼고, EQ에서 500&nbsp;Hz를 2.5&nbsp;dB 깎아 중저역이 쌓이지 않게 했습니다.</p>
  <p>느리고 무거운 리프에 쓴 변형도 있습니다. Thall 8-String에서 Gain을 5.1로 내리고, Bass 8.1, Mid 8.6, Mid Freq를 500&nbsp;Hz로 내리고, Treble 4.1, Boost Tone 4.3. 게인은 줄이고 중저역은 늘리되, 앰프 앞에서 조이는 세팅은 그대로 뒀습니다.</p>

  <h2>4. 게이트: 낮은 줄을 듣게</h2>
  <p>게이트는 자기 키 필터를 거친 소리를 듣고 열고 닫습니다. Thall 8-String은 <b>Gate Key HPF</b>를 70&nbsp;Hz로 낮춰서 게이트가 낮은 음을 더 잘 듣고, 길게 누르는 처그에서 닫히지 않게 했습니다. 끊어 치는 리프를 위해 스레시홀드는 높게(−52&nbsp;dB), 릴리즈는 짧게(30&nbsp;ms) 했습니다. 자세한 건 <a href="../djent-noise-gate/">노이즈 게이트 세팅</a>에 있습니다.</p>

  <h2>5. 로우 컷: 가장 낮은 음보다 아래</h2>
  <p>Thall 8-String의 EQ Low Cut은 45&nbsp;Hz로, 8현의 F♯(약 46&nbsp;Hz) 바로 아래입니다. 낮은 C♯(약 35&nbsp;Hz)으로 맞춘 9현이라면 30&nbsp;Hz 정도로 내려 보거나, 그대로 두고 그 옥타브는 믹스에서 베이스 기타에 맡기세요.</p>

  <h2>6. 튜닝부터</h2>
  <p>내장 튜너는 9현의 C♯1(약 34.6&nbsp;Hz)까지 읽습니다. 낮은 줄이 조금만 낮아도 세팅과 상관없이 뭉개져 들립니다.</p>

  <h2>Thall 8-String 프리셋 값 전체</h2>
  @@THALL@@
  <p>표에 없는 값은 모두 기본값입니다.</p>
''')

P[('ers', 'ja')] = dict(
    title='8弦・9弦ギターの音作り：低音をタイトにする設定（ジェント） | DjentForge',
    desc='8弦・9弦ギターの低音をタイトにする設定。ブーストのTight、アンプのTight、ゲートのキーフィルター、ローカット、ミッドを、無料ジェント プリセットの実際の値と一緒に解説します。',
    h1='8弦・9弦ギターの音作り：低音がつぶれない設定',
    about=['8弦ギター 音作り', '9弦ギター', 'ジェント', '多弦ギター', 'アンプシミュレーター'],
    tldr=['8弦のいちばん低いF♯は約46&nbsp;Hz、9弦のC♯は約35&nbsp;Hz。これほど低い音を大きく歪ませるとつぶれます。',
          'アンプの後ろでベースを下げるより、アンプの<i>前で</i>低音を削ります（ブーストTight、アンプTight）。',
          'ゲートが低い弦をよく聞けるようにキーフィルターを下げ、ローカットは最低音より下に置きます。',
          '<b>Thall 8-String</b>プリセットがこれを全部やっています。正確な値は下の表にあります。'],
    body='''
  <h2>低い弦がつぶれる理由</h2>
  <p>歪みは音ごとに倍音を足すだけでなく、複数の音や低音のエネルギーを混ぜ合わせます。入力が低く大きいほど、にじみます。6弦の最低音Eは約82&nbsp;Hzですが、8弦のF♯は約46&nbsp;Hz、9弦のC♯は約35&nbsp;Hzなので、アンプに入る信号のうち超低域がずっと多くなります。</p>
  <p>だから「アンプのベースを下げる」ではあまり直りません。つぶれはもう起きているからです。ゲインの<i>前に</i>入る低音を減らします。</p>

  <h2>1. アンプの前で締める</h2>
  <ul>
    <li><b>Boost Tight</b>（プレシジョン・ブースト）はアンプに入る音の低域を削ります。Thall 8-Stringは初期値450&nbsp;Hzから650&nbsp;Hzに上げています。</li>
    <li>アンプの<b>Tight</b>もプリアンプの中で同じ働きをします：110&nbsp;Hzではなく140&nbsp;Hz。</li>
    <li>速いブリッジミュートで低い音がぼやけなくなるところまで上げたら止めます。上げすぎるとリフが軽くなります。</li>
  </ul>

  <h2>2. 重さはゲインの後ろで戻す</h2>
  <p>アンプの前で削った低音は、歪みを濁さないアンプの後ろで戻します。パワーアンプのResonance（Thall：70&nbsp;Hzで6.5）とCab Thump（80&nbsp;Hzで5.0&nbsp;dB）です。どちらも低い弦に合わせて初期値より低い周波数にしています。</p>

  <h2>3. ミッド：音程が聞こえるところ</h2>
  <p>低い弦の音程は、おもに上の倍音で聞こえます。Thall 8-StringはMidを7.0に上げてMid Freqを850&nbsp;Hzに移し、EQで500&nbsp;Hzを2.5&nbsp;dB削って中低域がたまらないようにしています。</p>
  <p>遅く重いリフで使った変化形もあります。Thall 8-StringからGainを5.1に下げ、Bass 8.1、Mid 8.6、Mid Freqを500&nbsp;Hzに下げ、Treble 4.1、Boost Tone 4.3。ゲインを減らして中低域を増やし、アンプの前で締める設定はそのままです。</p>

  <h2>4. ゲート：低い弦を聞かせる</h2>
  <p>ゲートは自分のキーフィルターを通した音を聞いて開閉します。Thall 8-Stringは<b>Gate Key HPF</b>を70&nbsp;Hzに下げ、ゲートが低い音をよく聞けるようにして、伸ばした刻みの途中で閉じないようにしています。止めの多いリフ向けに、スレッショルドは高め（−52&nbsp;dB）、リリースは短め（30&nbsp;ms）です。詳しくは<a href="../djent-noise-gate/">ノイズゲート設定</a>へ。</p>

  <h2>5. ローカット：最低音より下に</h2>
  <p>Thall 8-StringのEQ Low Cutは45&nbsp;Hzで、8弦のF♯（約46&nbsp;Hz）のすぐ下です。低いC♯（約35&nbsp;Hz）に合わせた9弦なら、30&nbsp;Hzくらいまで下げてみるか、そのままにしてそのオクターブはミックスでベースに任せましょう。</p>

  <h2>6. まずチューニング</h2>
  <p>内蔵チューナーは9弦のC♯1（約34.6&nbsp;Hz）まで読めます。低い弦が少し低いだけで、設定に関係なくつぶれて聞こえます。</p>

  <h2>Thall 8-Stringプリセットの値</h2>
  @@THALL@@
  <p>表にない値はすべて初期値です。</p>
''')

GATE_ROWS = [
    # (control, range, default, what it does) per language is in the text; values here
    ('Threshold', '−96 … 0 dB', '−58 dB'),
    ('Attack', '0.05 … 20 ms', '0.3 ms'),
    ('Hold', '0 … 250 ms', '12 ms'),
    ('Release', '1 … 600 ms', '45 ms'),
    ('Range', '−100 … 0 dB', '−90 dB'),
    ('Key HPF', '20 … 1000 Hz', '90 Hz'),
    ('Post Amp', 'On / Off', 'On'),
]
GATE_PRESETS = [
    ('Modern Djent Rhythm', '−58 dB', '45 ms', '90 Hz'),
    ('Thall 8-String', '−52 dB', '30 ms', '70 Hz'),
    ('Seven-String Chug', '−60 dB', '45 ms', '90 Hz'),
    ('Tight &amp; Dry (DI Monitor)', '−58 dB', '20 ms (Hold 5 ms)', '90 Hz'),
    ('Glass Lead', '−66 dB', '120 ms', '90 Hz'),
]


def gate_tables(h1, h2):
    a = ''.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % r for r in GATE_ROWS)
    b = ''.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % r for r in GATE_PRESETS)
    return ('<div class="tbl"><table>\n    <tr><th>%s</th><th>%s</th><th>%s</th></tr>\n    %s\n  </table></div>' % (h1[0], h1[1], h1[2], a),
            '<div class="tbl"><table>\n    <tr><th>%s</th><th>Threshold</th><th>Release</th><th>Key HPF</th></tr>\n    %s\n  </table></div>' % (h2, b))


P[('gate', 'en')] = dict(
    title='Djent Noise Gate Settings: Threshold, Release and Key Filter | DjentForge',
    desc='How to set a noise gate for djent and stop-start metal riffs: threshold, hold, release, range and key filter, step by step, with the gate values of real presets.',
    h1='Djent noise gate settings',
    about=['djent noise gate', 'noise gate settings', 'metal guitar', 'amp sim plugin'],
    tldr=['In djent the silence between chugs is part of the riff, so the gate matters as much as the amp.',
          'Gate the clean DI <i>before</i> the gain, and apply the same gate again after the amp so its hiss stops too.',
          'Set the threshold with the guitar silent, then check it against a held note. Short release for stops, longer for leads.',
          'A start: threshold −58&nbsp;dB, release 45&nbsp;ms (DjentForge\'s defaults). Hard stops: −52&nbsp;dB and 30&nbsp;ms.'],
    body='''
  <h2>Where the gate goes</h2>
  <p>High gain raises the noise along with the guitar. A gate placed after the distortion has to tell a quiet note tail from loud hiss, which is hard. A gate placed before it hears the clean DI, where the gap between playing and silence is much clearer.</p>
  <p>DjentForge's gate listens to the clean DI and applies the same opening and closing before the amp and, with <b>Post Amp</b> on (the default), again after the amp. That's the usual djent setup: a gate keyed from the DI.</p>

  <h2>1. Threshold</h2>
  <ol>
    <li>Hold the strings still and turn the threshold up until the hiss between notes disappears.</li>
    <li>Play a sustained note or chord and let it ring. If the gate chops the end off, turn the threshold back down a few dB.</li>
    <li>Play your fastest palm-muted part. Every hit should open the gate. If quiet hits get swallowed, lower the threshold.</li>
  </ol>

  <h2>2. Release and hold</h2>
  <p>Release is how fast the gate closes once you stop. For stop-start rhythm, short: 20–45&nbsp;ms. For leads and ringing chords, longer: the Glass Lead preset uses 120&nbsp;ms. Hold keeps the gate open a moment before the release starts. Raise it if the gate flutters on a decaying note.</p>

  <h2>3. Key filter (Key HPF)</h2>
  <p>The key filter is a high-pass on what the gate <i>hears</i>, not on what you hear. Higher, and the gate reacts more to pick attack and less to low-end rumble or the other strings ringing. Lower, and it hears more of the low strings, which keeps it from closing on a long low chug. On 8- and 9-strings, go lower: Thall 8-String uses 70&nbsp;Hz.</p>

  <h2>4. Range and attack</h2>
  <p>Range is how far the gate turns the sound down when it's closed. −90&nbsp;dB is near silence. If the gaps sound unnaturally dead, try something like −30&nbsp;dB. Attack can usually stay at the default 0.3&nbsp;ms: longer softens the pick.</p>

  <h2>Every control, with its range</h2>
  @@GATE1@@

  <h2>Gate settings in the presets</h2>
  @@GATE2@@
  <p>For the rest of the chain, see the <a href="../tight-djent-rhythm-tone/">tight djent rhythm tone checklist</a>.</p>
''')

P[('gate', 'ko')] = dict(
    title='젠트 노이즈 게이트 세팅: 스레시홀드·릴리즈·키 필터 | DjentForge',
    desc='젠트처럼 끊어 치는 메탈 리프에 맞는 노이즈 게이트 세팅. 스레시홀드, 홀드, 릴리즈, 레인지, 키 필터를 순서대로, 실제 프리셋의 게이트 값과 함께 정리했습니다.',
    h1='젠트 노이즈 게이트 세팅',
    about=['노이즈 게이트 세팅', '젠트', '메탈 기타', '기타 앰프 플러그인'],
    tldr=['젠트에서는 처그 사이의 무음도 리프의 일부라서, 게이트가 앰프만큼 중요합니다.',
          '게인 <i>앞에서</i> 깨끗한 DI를 게이트하고, 같은 게이트를 앰프 뒤에도 한 번 더 걸어 앰프 잡음까지 끊습니다.',
          '스레시홀드는 기타를 쉬게 한 상태에서 맞추고, 길게 울리는 음으로 확인합니다. 끊는 리프는 릴리즈 짧게, 리드는 길게.',
          '시작점: 스레시홀드 −58&nbsp;dB, 릴리즈 45&nbsp;ms (DjentForge 기본값). 딱 끊기는 리프: −52&nbsp;dB, 30&nbsp;ms.'],
    body='''
  <h2>게이트는 어디에</h2>
  <p>게인을 많이 올리면 기타와 함께 잡음도 커집니다. 디스토션 뒤에 있는 게이트는 작은 음의 꼬리와 큰 잡음을 구분해야 해서 어렵습니다. 디스토션 앞의 게이트는 깨끗한 DI를 듣기 때문에 연주와 무음의 차이가 훨씬 분명합니다.</p>
  <p>DjentForge의 게이트는 깨끗한 DI를 듣고, 같은 열림·닫힘을 앰프 앞에 걸고, <b>Post Amp</b>가 켜져 있으면(기본값) 앰프 뒤에도 한 번 더 겁니다. DI를 키로 쓰는 게이트, 젠트에서 흔히 쓰는 방식입니다.</p>

  <h2>1. 스레시홀드</h2>
  <ol>
    <li>줄을 손으로 잡아 소리를 멈추고, 음 사이의 잡음이 없어질 때까지 스레시홀드를 올립니다.</li>
    <li>음이나 코드를 길게 울려 봅니다. 끝이 잘리면 스레시홀드를 몇 dB 내립니다.</li>
    <li>가장 빠른 팜뮤트 부분을 쳐 봅니다. 모든 타격에 게이트가 열려야 합니다. 작은 타격이 묻히면 스레시홀드를 내립니다.</li>
  </ol>

  <h2>2. 릴리즈와 홀드</h2>
  <p>릴리즈는 연주를 멈춘 뒤 게이트가 닫히는 속도입니다. 끊어 치는 리듬은 짧게(20~45&nbsp;ms), 리드나 울리는 코드는 길게 둡니다. Glass Lead 프리셋은 120&nbsp;ms입니다. 홀드는 릴리즈가 시작되기 전에 게이트를 잠깐 열어 둡니다. 줄어드는 음에서 게이트가 떨리듯 열렸다 닫혔다 하면 올리세요.</p>

  <h2>3. 키 필터 (Key HPF)</h2>
  <p>키 필터는 내가 듣는 소리가 아니라 게이트가 <i>듣는</i> 소리에 거는 하이패스입니다. 높이면 게이트가 피킹 어택에 더 반응하고, 저음 울림이나 다른 줄의 울림에는 덜 반응합니다. 낮추면 낮은 줄을 더 잘 들어서, 길게 누르는 낮은 처그에서 닫히지 않습니다. 8현·9현이면 낮추세요. Thall 8-String은 70&nbsp;Hz입니다.</p>

  <h2>4. 레인지와 어택</h2>
  <p>레인지는 게이트가 닫혔을 때 소리를 얼마나 줄일지입니다. −90&nbsp;dB면 거의 무음입니다. 사이가 너무 죽은 것처럼 들리면 −30&nbsp;dB 정도로 해 보세요. 어택은 보통 기본값 0.3&nbsp;ms로 두면 됩니다. 길게 하면 피킹이 부드러워집니다.</p>

  <h2>모든 노브와 범위</h2>
  @@GATE1@@

  <h2>프리셋의 게이트 값</h2>
  @@GATE2@@
  <p>나머지 신호 순서는 <a href="../djent-tone-guide/">젠트 톤 7단계 체크리스트</a>를 보세요.</p>
''')

P[('gate', 'ja')] = dict(
    title='ジェントのノイズゲート設定：スレッショルド・リリース・キーフィルター | DjentForge',
    desc='ジェントのように刻んで止めるメタルのリフに合うノイズゲートの設定。スレッショルド、ホールド、リリース、レンジ、キーフィルターを順番に、実際のプリセットの値と一緒に解説します。',
    h1='ジェントのノイズゲート設定',
    about=['ノイズゲート 設定', 'ジェント', 'メタル ギター', 'アンプシミュレーター'],
    tldr=['ジェントでは刻みの間の無音もリフの一部なので、ゲートはアンプと同じくらい大事です。',
          'ゲインの<i>前で</i>クリーンなDIにゲートをかけ、同じゲートをアンプの後ろにもかけてアンプのノイズも止めます。',
          'スレッショルドはギターを止めた状態で合わせ、伸ばした音で確認します。止めるリフはリリース短め、リードは長め。',
          '出発点：スレッショルド−58&nbsp;dB、リリース45&nbsp;ms（DjentForgeの初期値）。ピタッと止めるなら−52&nbsp;dB、30&nbsp;ms。'],
    body='''
  <h2>ゲートはどこに置くか</h2>
  <p>ゲインを上げると、ギターと一緒にノイズも大きくなります。歪みの後ろにあるゲートは、小さな音の余韻と大きなノイズを見分けなければならず難しくなります。歪みの前のゲートはクリーンなDIを聞くので、弾いているときと無音の差がずっとはっきりしています。</p>
  <p>DjentForgeのゲートはクリーンなDIを聞き、同じ開閉をアンプの前にかけ、<b>Post Amp</b>がオン（初期値）ならアンプの後ろにももう一度かけます。DIをキーにしたゲート、ジェントでよく使われるやり方です。</p>

  <h2>1. スレッショルド</h2>
  <ol>
    <li>弦を押さえて音を止め、音の間のノイズが消えるまでスレッショルドを上げます。</li>
    <li>音やコードを長く鳴らします。最後が切れるなら、スレッショルドを数dB下げます。</li>
    <li>いちばん速いブリッジミュートの部分を弾きます。すべての音でゲートが開くはずです。小さい音が消えるならスレッショルドを下げます。</li>
  </ol>

  <h2>2. リリースとホールド</h2>
  <p>リリースは弾くのをやめてからゲートが閉じる速さです。止めの多いリズムは短く（20〜45&nbsp;ms）、リードや鳴らすコードは長くします。Glass Leadプリセットは120&nbsp;msです。ホールドはリリースが始まる前にゲートを少し開けておきます。減衰する音でゲートがパタパタ開閉するなら上げましょう。</p>

  <h2>3. キーフィルター（Key HPF）</h2>
  <p>キーフィルターは、聞こえる音ではなくゲートが<i>聞く</i>音にかけるハイパスです。上げるとピッキングのアタックによく反応し、低音の響きやほかの弦の鳴りには反応しにくくなります。下げると低い弦をよく聞くので、長く伸ばす低い刻みで閉じません。8弦・9弦なら下げましょう。Thall 8-Stringは70&nbsp;Hzです。</p>

  <h2>4. レンジとアタック</h2>
  <p>レンジは閉じたときにどれだけ音を下げるかです。−90&nbsp;dBならほぼ無音。間が死んだように聞こえるなら−30&nbsp;dBくらいを試してください。アタックはふつう初期値0.3&nbsp;msのままで大丈夫です。長くするとピッキングが柔らかくなります。</p>

  <h2>すべてのつまみと範囲</h2>
  @@GATE1@@

  <h2>プリセットのゲート値</h2>
  @@GATE2@@
  <p>ほかの部分は<a href="../djent-tone-guide/">ジェントの音作り7ステップ</a>を見てください。</p>
''')


# ---------------------------------------------------------------- overdrive settings (2026-12-22)
# Numbers below were computed by running the plugin's own Source/DSP/Overdrive.h on test sines at
# 48 kHz (small signal = 0.02 peak; "DI level" = 0.2 peak, the level testOverdrive uses). Preset values
# from Source/core/Presets.cpp (J-Pop Crunch, J-Rock Cutting, J-Rock Lead). The high-gain boost row is
# not a factory preset: it is a starting point checked with the same calculation.

def tbl(head, rows):
    h = ''.join('<th>%s</th>' % x for x in head)
    r = ''.join('<tr>' + ''.join('<td>%s</td>' % x for x in row) + '</tr>\n    ' for row in rows)
    return '<div class="tbl"><table>\n    <tr>%s</tr>\n    %s</table></div>' % (h, r)

OD_KNOBS = {
    'ko': (('노브', '값', '실제로 바뀌는 것'), [
        ('Drive', '0 / 3 / 5 / 7.5 / 10', '클리퍼 앞 게인 6 / 16 / 23 / 32 / 40&nbsp;dB. 220&nbsp;Hz 테스트 신호의 왜곡률(THD) 0.2 / 2.8 / 10 / 27 / 37%'),
        ('Tone', '5 / 6 / 7', '하이컷 3.8 / 4.8 / 6.0&nbsp;kHz, 2.5&nbsp;kHz 위 셸프 0 / +0.8 / +1.6&nbsp;dB'),
        ('Tight', '280 / 350 / 450 / 600&nbsp;Hz', '클리핑되는 쪽에서 6번줄 개방(82&nbsp;Hz)이 11 / 13 / 15 / 17&nbsp;dB 덜 들어감. 원음은 깎지 않음'),
        ('Bite', '0 / 5 / 10', '2.3&nbsp;kHz 중심 +0 / +6 / +12&nbsp;dB (한 칸 1.2&nbsp;dB)'),
        ('Level', '−12 ~ +12&nbsp;dB', '0&nbsp;dB면 보통 기타 DI에서 페달을 껐을 때와 비슷한 크기'),
    ]),
    'en': (('Knob', 'Value', 'What actually changes'), [
        ('Drive', '0 / 3 / 5 / 7.5 / 10', 'gain in front of the clipper: 6 / 16 / 23 / 32 / 40&nbsp;dB. Distortion (THD) on a 220&nbsp;Hz test tone: 0.2 / 2.8 / 10 / 27 / 37%'),
        ('Tone', '5 / 6 / 7', 'high cut at 3.8 / 4.8 / 6.0&nbsp;kHz, shelf above 2.5&nbsp;kHz of 0 / +0.8 / +1.6&nbsp;dB'),
        ('Tight', '280 / 350 / 450 / 600&nbsp;Hz', 'the open low E (82&nbsp;Hz) goes into the clipper 11 / 13 / 15 / 17&nbsp;dB lower. The clean signal is not cut'),
        ('Bite', '0 / 5 / 10', '+0 / +6 / +12&nbsp;dB around 2.3&nbsp;kHz (1.2&nbsp;dB per step)'),
        ('Level', '−12 to +12&nbsp;dB', 'at 0&nbsp;dB a typical guitar DI plays at about the bypassed loudness'),
    ]),
    'ja': (('つまみ', '値', '実際に変わるもの'), [
        ('Drive', '0 / 3 / 5 / 7.5 / 10', 'クリッパー前のゲイン 6 / 16 / 23 / 32 / 40&nbsp;dB。220&nbsp;Hzのテスト信号での歪み率（THD）0.2 / 2.8 / 10 / 27 / 37%'),
        ('Tone', '5 / 6 / 7', 'ハイカット 3.8 / 4.8 / 6.0&nbsp;kHz、2.5&nbsp;kHzより上のシェルフ 0 / +0.8 / +1.6&nbsp;dB'),
        ('Tight', '280 / 350 / 450 / 600&nbsp;Hz', 'クリップされる側で6弦開放（82&nbsp;Hz）が11 / 13 / 15 / 17&nbsp;dB小さく入る。原音は削らない'),
        ('Bite', '0 / 5 / 10', '2.3&nbsp;kHz中心で+0 / +6 / +12&nbsp;dB（1目盛り1.2&nbsp;dB）'),
        ('Level', '−12〜+12&nbsp;dB', '0&nbsp;dBなら一般的なギターDIでペダルを切ったときとほぼ同じ音量'),
    ]),
}

OD_USES = {
    'ko': (('용도', 'Drive', 'Tone', 'Level', 'Tight', 'Bite', '앰프 Gain'), [
        ('밝은 크런치 (J-Pop Crunch)', '5.5', '6.5', '+4', '350', '6', '3.6'),
        ('16비트 커팅 (J-Rock Cutting)', '3', '7', '+3', '450', '7', '2.6'),
        ('리드 (J-Rock Lead)', '7.5', '6', '+3', '280', '5', '4.5'),
        ('하이게인 앞 타이트 부스트*', '0~1', '6', '+6', '700', '5', '그대로'),
    ]),
    'en': (('Use', 'Drive', 'Tone', 'Level', 'Tight', 'Bite', 'Amp Gain'), [
        ('Bright crunch (J-Pop Crunch)', '5.5', '6.5', '+4', '350', '6', '3.6'),
        ('16th-note cutting (J-Rock Cutting)', '3', '7', '+3', '450', '7', '2.6'),
        ('Lead (J-Rock Lead)', '7.5', '6', '+3', '280', '5', '4.5'),
        ('Tight boost into high gain*', '0–1', '6', '+6', '700', '5', 'unchanged'),
    ]),
    'ja': (('用途', 'Drive', 'Tone', 'Level', 'Tight', 'Bite', 'アンプGain'), [
        ('明るいクランチ（J-Pop Crunch）', '5.5', '6.5', '+4', '350', '6', '3.6'),
        ('16分カッティング（J-Rock Cutting）', '3', '7', '+3', '450', '7', '2.6'),
        ('リード（J-Rock Lead）', '7.5', '6', '+3', '280', '5', '4.5'),
        ('ハイゲイン前のタイトブースト*', '0〜1', '6', '+6', '700', '5', 'そのまま'),
    ]),
}

P[('od', 'ko')] = dict(
    title='오버드라이브 세팅 가이드: Drive·Tone·Level·Tight·Bite 상황별 값 | DjentForge',
    desc='기타 오버드라이브 세팅을 크런치, 커팅, 리드, 하이게인 부스트로 나눠 정리했습니다. 노브 값마다 실제로 바뀌는 게인과 주파수를 플러그인 코드로 계산한 수치로 보여 줍니다.',
    h1='오버드라이브 세팅 가이드: 상황별 Drive·Tone·Level 값',
    about=['오버드라이브 세팅', '기타 오버드라이브', '크런치 톤', '부스트', '기타 앰프 플러그인'],
    tldr=['먼저 역할을 정합니다. 페달로 크런치를 <b>만들</b> 건지(앰프 게인 낮게), 하이게인 앰프를 <b>밀어 줄</b> 건지(Drive 낮게, Level 높게).',
          'Drive 3까지는 거의 깨끗하고(왜곡률 3% 미만), 5에서 약 10%, 7.5에서 약 27%입니다. 리듬은 3~5.5, 리드는 7~8이 시작점입니다.',
          'Tight는 클리핑되는 쪽의 저음만 줄입니다. 350&nbsp;Hz면 6번줄 개방이 약 13&nbsp;dB 덜 들어가서 코드가 뭉개지지 않습니다.',
          'Level 0&nbsp;dB는 페달을 껐을 때와 비슷한 크기입니다. 켜고 끄며 비교할 때는 Level부터 0으로 두세요.'],
    body='''
  <h2>1. 먼저 정할 것: 소리를 만드나, 앰프를 밀어 주나</h2>
  <p>오버드라이브를 쓰는 방법은 크게 두 가지입니다.</p>
  <ul>
    <li><b>페달이 소리를 만든다</b>: 앰프 게인은 2.5~4.5 정도로 낮게 두고, 페달의 Drive로 크런치를 만듭니다. 밝고 코드가 잘 갈라지는 J-POP·J-ROCK 기타가 이 방식입니다.</li>
    <li><b>페달이 앰프를 밀어 준다</b>: 이미 게인이 높은 앰프 앞에서 Drive는 거의 0, Level은 높게 둡니다. 페달은 거의 깨끗하게 저음을 줄이고 중고역을 올려 앰프에 보내는 역할만 합니다. 팜뮤트가 단단해집니다.</li>
  </ul>
  <p>두 역할을 한 번에 하려고 Drive와 앰프 Gain을 둘 다 높이면 소리가 뭉개집니다. 둘 중 하나만 높이세요.</p>

  <h2>2. 노브 값마다 실제로 바뀌는 것</h2>
  @@ODKNOBS@@
  <p>왜곡률은 기타 DI 정도 크기의 220&nbsp;Hz 사인파(Tone 6, Bite 5, Tight 320&nbsp;Hz)를 플러그인의 오버드라이브 코드에 넣어 계산했습니다. 실제 화음과 피킹에서는 숫자가 달라지지만, Drive를 한 칸 올릴 때 얼마나 더 찌그러지는지 감을 잡는 데는 충분합니다.</p>

  <h2>3. 상황별 시작값</h2>
  @@ODUSES@@
  <p>위의 세 줄은 DjentForge에 들어 있는 프리셋의 실제 값입니다. 프리셋을 불러온 뒤 Drive만 한두 칸 움직여 보는 게 가장 빠릅니다.</p>
  <p>* 하이게인용 부스트는 프리셋이 아니라 같은 계산으로 확인한 시작값입니다. Drive 1, Tight 700&nbsp;Hz, Level +6이면 페달 자체의 왜곡률은 0.1% 정도로 거의 깨끗하고, 앰프에 들어가는 6번줄 개방(82&nbsp;Hz)은 1&nbsp;kHz보다 약 10&nbsp;dB 낮아집니다. 젠트용 프리셋은 이 역할을 따로 있는 Precision Boost로 하니, 둘을 바꿔 가며 비교해 보세요.</p>

  <h2>4. 세게 칠수록 Tight가 덜 듣습니다</h2>
  <p>Tight는 클리핑될 복사본에만 걸리는 필터입니다. Drive가 높으면 복사본은 거의 항상 클리핑되어 크기가 눌리기 때문에, 세게 칠수록 Tight로 줄인 저음 차이도 함께 눌려 작아집니다.</p>
  <p>J-Rock Lead 값(Drive 7.5, Tight 280&nbsp;Hz)으로 계산하면, 아주 작게 칠 때는 82&nbsp;Hz가 1&nbsp;kHz보다 약 11.5&nbsp;dB 작지만 기타 DI 정도 크기에서는 약 2&nbsp;dB 차이밖에 나지 않습니다. 같은 계산에서 J-Rock Cutting(Drive 3, Tight 450&nbsp;Hz)은 DI 크기에서도 약 12&nbsp;dB 차이를 유지합니다.</p>
  <p>그래서 <b>Drive를 높인 리드에서 저음이 붕붕거리면</b> Tight를 올리기보다 Drive를 한 칸 내리거나 앰프의 Bass를 줄이는 쪽이 효과가 큽니다.</p>

  <h2>5. 자주 하는 실수</h2>
  <ul>
    <li><b>커진 볼륨을 좋은 소리로 착각</b>: 소리가 커지면 대부분 더 좋게 들립니다. Level을 0&nbsp;dB에 두고 켜고 끄며 비교한 다음, 필요한 만큼만 올리세요.</li>
    <li><b>Tone을 너무 올림</b>: Tone 7이면 하이컷이 약 6&nbsp;kHz까지 열리고 고역이 1.6&nbsp;dB 올라갑니다. 싱글 픽업이나 밝은 캐비닛에서는 6 근처가 덜 거칩니다.</li>
    <li><b>Bite와 앰프 Presence를 동시에 최대로</b>: 둘 다 피킹 어택 쪽을 올리는 노브입니다. 하나를 올렸으면 다른 하나는 기본값 근처에 두세요.</li>
    <li><b>7·8현에서 Tight를 그대로 둠</b>: 줄이 낮아질수록 클리퍼에 들어가는 저음이 많아집니다. 저음현이 뭉개지면 Tight를 450~600&nbsp;Hz로 올려 보세요. 원음은 깎이지 않으니 생각보다 얇아지지 않습니다.</li>
  </ul>
  <p>페달 안쪽의 구조는 <a href="../overdrive/">오버드라이브의 원리</a>에, 앰프와 캐비닛까지 이어지는 순서는 <a href="../djent-tone-guide/">젠트 톤 가이드</a>에 있습니다. J-Rock Lead 프리셋으로 친 짧은 영상은 <a href="https://youtube.com/shorts/uWu5O4VvqZY" rel="noopener">유튜브</a>에서 들어 볼 수 있습니다.</p>
''')

P[('od', 'en')] = dict(
    title='Overdrive Settings Guide: Drive, Tone, Level, Tight, Bite | DjentForge',
    desc='Overdrive settings for crunch, cutting rhythm, lead and a tight boost into high gain, with what each knob value really does, computed from the pedal\'s code.',
    h1='Overdrive settings: Drive, Tone and Level for each use',
    about=['overdrive settings', 'guitar overdrive', 'crunch tone', 'boost', 'amp sim plugin'],
    tldr=['Decide the job first: does the pedal <b>make</b> the crunch (amp gain low), or <b>push</b> a high-gain amp (Drive low, Level high)?',
          'Up to Drive 3 it stays almost clean (under 3% distortion); about 10% at 5 and 27% at 7.5. Start rhythm at 3 to 5.5, lead at 7 to 8.',
          'Tight only cuts lows in the part that gets clipped. At 350&nbsp;Hz the open low E goes in about 13&nbsp;dB lower, so chords don\'t smear.',
          'Level 0&nbsp;dB plays at about the bypassed loudness. Leave it at 0 when you compare on and off.'],
    body='''
  <h2>1. First decide: make the sound, or push the amp?</h2>
  <p>There are two ways to use an overdrive.</p>
  <ul>
    <li><b>The pedal makes the sound</b>: keep the amp gain low, around 2.5 to 4.5, and get the crunch from the pedal's Drive. This is the bright, open-chord J-pop and J-rock guitar sound.</li>
    <li><b>The pedal pushes the amp</b>: in front of an amp that already has plenty of gain, set Drive near 0 and Level high. The pedal stays nearly clean and only trims lows and lifts upper mids on the way in. Palm mutes tighten up.</li>
  </ul>
  <p>Raising both Drive and amp Gain to do both jobs at once is how tones turn to mush. Raise one or the other.</p>

  <h2>2. What each knob value really does</h2>
  @@ODKNOBS@@
  <p>Distortion figures come from running a 220&nbsp;Hz sine at guitar-DI level (Tone 6, Bite 5, Tight 320&nbsp;Hz) through the plugin's overdrive code. Real chords and picking give different numbers, but it shows how much dirtier each step of Drive gets.</p>

  <h2>3. Starting points by use</h2>
  @@ODUSES@@
  <p>The first three rows are the real values of presets that ship with DjentForge. Load one and move only Drive a step or two: that's the quickest way in.</p>
  <p>* The high-gain boost is not a preset; it's a starting point checked with the same calculation. At Drive 1, Tight 700&nbsp;Hz and Level +6 the pedal itself stays at about 0.1% distortion, and the open low E (82&nbsp;Hz) reaches the amp about 10&nbsp;dB below 1&nbsp;kHz. The djent presets do this job with the separate Precision Boost, so try both.</p>

  <h2>4. Tight works less the harder you play</h2>
  <p>Tight filters only the copy that gets clipped. At high Drive that copy is clipped almost all the time, so its level is squashed, and the low-end difference Tight made gets squashed with it.</p>
  <p>With the J-Rock Lead values (Drive 7.5, Tight 280&nbsp;Hz), 82&nbsp;Hz sits about 11.5&nbsp;dB below 1&nbsp;kHz when you play very softly, but only about 2&nbsp;dB below at guitar-DI level. In the same calculation J-Rock Cutting (Drive 3, Tight 450&nbsp;Hz) keeps about 12&nbsp;dB at DI level.</p>
  <p>So <b>if a high-Drive lead gets boomy</b>, dropping Drive a step or lowering the amp's Bass does more than raising Tight.</p>

  <h2>5. Common mistakes</h2>
  <ul>
    <li><b>Hearing louder as better</b>: louder almost always sounds better. Compare on and off at Level 0&nbsp;dB, then raise it only as far as you need.</li>
    <li><b>Tone too high</b>: at Tone 7 the high cut opens to about 6&nbsp;kHz and the top end rises 1.6&nbsp;dB. With single coils or a bright cab, around 6 is less harsh.</li>
    <li><b>Bite and amp Presence both maxed</b>: both lift the pick attack. If you raise one, leave the other near its default.</li>
    <li><b>Same Tight on a 7- or 8-string</b>: lower strings send more low end into the clipper. If the low strings smear, try Tight at 450 to 600&nbsp;Hz. The clean signal is never cut, so it gets less thin than you'd expect.</li>
  </ul>
  <p>How the pedal works inside is in <a href="../overdrive/">How our overdrive works</a>; the full chain through amp and cab is in the <a href="../tight-djent-rhythm-tone/">tight djent rhythm tone checklist</a>. A short clip of the J-Rock Lead preset is on <a href="https://youtube.com/shorts/E-iyAjPjw0k" rel="noopener">YouTube</a>.</p>
''')

P[('od', 'ja')] = dict(
    title='オーバードライブの設定：Drive・Tone・Level・Tight・Biteの用途別の値 | DjentForge',
    desc='ギターのオーバードライブ設定を、クランチ、カッティング、リード、ハイゲイン前のブーストに分けてまとめました。つまみの値ごとに実際に変わるゲインと周波数を、プラグインのコードで計算した数値で示します。',
    h1='オーバードライブの設定：用途別のDrive・Tone・Level',
    about=['オーバードライブ 設定', 'ギター オーバードライブ', 'クランチ', 'ブースト', 'アンプシミュレーター'],
    tldr=['まず役割を決めます。ペダルでクランチを<b>作る</b>のか（アンプのゲインは低め）、ハイゲインのアンプを<b>押す</b>のか（Driveは低く、Levelは高く）。',
          'Drive 3まではほぼクリーン（歪み率3%未満）、5で約10%、7.5で約27%です。リズムは3〜5.5、リードは7〜8から始めてください。',
          'Tightはクリップされる側の低音だけを減らします。350&nbsp;Hzなら6弦開放が約13&nbsp;dB小さく入り、コードが潰れません。',
          'Level 0&nbsp;dBはペダルを切ったときとほぼ同じ音量です。オン・オフで比べるときはLevelを0にしてください。'],
    body='''
  <h2>1. まず決めること：音を作るか、アンプを押すか</h2>
  <p>オーバードライブの使い方は大きく2つです。</p>
  <ul>
    <li><b>ペダルが音を作る</b>：アンプのゲインは2.5〜4.5くらいに下げ、ペダルのDriveでクランチを作ります。明るくコードが分離するJ-POP・J-ROCKのギターはこの方法です。</li>
    <li><b>ペダルがアンプを押す</b>：すでにゲインが高いアンプの前で、Driveはほぼ0、Levelは高めにします。ペダルはほぼクリーンなまま、低音を減らして中高域を上げてアンプに送るだけです。ブリッジミュートが締まります。</li>
  </ul>
  <p>両方を一度にやろうとしてDriveとアンプのGainを両方上げると、音が潰れます。どちらか一方だけ上げてください。</p>

  <h2>2. つまみの値ごとに実際に変わるもの</h2>
  @@ODKNOBS@@
  <p>歪み率は、ギターDIくらいの大きさの220&nbsp;Hzのサイン波（Tone 6、Bite 5、Tight 320&nbsp;Hz）をプラグインのオーバードライブのコードに通して計算しました。実際のコードやピッキングでは数値が変わりますが、Driveを1目盛り上げるとどれだけ歪むかの目安になります。</p>

  <h2>3. 用途別のスタート値</h2>
  @@ODUSES@@
  <p>上の3行はDjentForgeに入っているプリセットの実際の値です。プリセットを読み込んで、Driveだけを1〜2目盛り動かすのが一番早いです。</p>
  <p>* ハイゲイン用のブーストはプリセットではなく、同じ計算で確かめたスタート値です。Drive 1、Tight 700&nbsp;Hz、Level +6なら、ペダル自体の歪み率は約0.1%でほぼクリーン、アンプに入る6弦開放（82&nbsp;Hz）は1&nbsp;kHzより約10&nbsp;dB低くなります。ジェント用のプリセットはこの役割を別のPrecision Boostでやっているので、両方を比べてみてください。</p>

  <h2>4. 強く弾くほどTightは効きにくくなります</h2>
  <p>Tightはクリップされるコピーにだけかかるフィルターです。Driveが高いとコピーはほぼ常にクリップされて大きさが潰れるので、強く弾くほどTightで減らした低音の差も一緒に潰れて小さくなります。</p>
  <p>J-Rock Leadの値（Drive 7.5、Tight 280&nbsp;Hz）で計算すると、とても弱く弾くときは82&nbsp;Hzが1&nbsp;kHzより約11.5&nbsp;dB小さいのに、ギターDIくらいの大きさでは約2&nbsp;dBの差しかありません。同じ計算でJ-Rock Cutting（Drive 3、Tight 450&nbsp;Hz）はDIの大きさでも約12&nbsp;dBの差を保ちます。</p>
  <p>なので、<b>Driveを上げたリードで低音がボワつくとき</b>は、Tightを上げるよりDriveを1目盛り下げるか、アンプのBassを下げるほうが効きます。</p>

  <h2>5. よくある失敗</h2>
  <ul>
    <li><b>大きくなった音量を良い音と勘違いする</b>：音は大きいほどたいてい良く聞こえます。Level 0&nbsp;dBでオン・オフを比べてから、必要な分だけ上げてください。</li>
    <li><b>Toneを上げすぎる</b>：Tone 7ではハイカットが約6&nbsp;kHzまで開き、高域が1.6&nbsp;dB上がります。シングルコイルや明るいキャビネットでは6前後のほうが耳に痛くありません。</li>
    <li><b>BiteとアンプのPresenceを両方最大にする</b>：どちらもピッキングのアタックを上げるつまみです。片方を上げたら、もう片方は初期値付近にしてください。</li>
    <li><b>7弦・8弦でTightをそのままにする</b>：弦が低くなるほどクリッパーに入る低音が増えます。低音弦が潰れるならTightを450〜600&nbsp;Hzに上げてみてください。原音は削られないので、思ったほど細くなりません。</li>
  </ul>
  <p>ペダルの中の仕組みは<a href="../overdrive/">DjentForgeのオーバードライブの仕組み</a>に、アンプとキャビネットまでの順番は<a href="../djent-tone-guide/">ジェントの音作り7ステップ</a>にあります。J-Rock Leadプリセットで弾いた短い動画は<a href="https://youtube.com/shorts/4Qo6elhx794" rel="noopener">YouTube</a>で聴けます。</p>
''')


TABLE_HEADS = {
    'en': {'thall': ('Control', 'Default'), 'gate1': ('Control', 'Range', 'Default'), 'gate2': 'Preset'},
    'ko': {'thall': ('노브', '기본값'), 'gate1': ('노브', '범위', '기본값'), 'gate2': '프리셋'},
    'ja': {'thall': ('つまみ', '初期値'), 'gate1': ('つまみ', '範囲', '初期値'), 'gate2': 'プリセット'},
}
# ---------------------------------------------------------------- compressor (numbers: scratchpad comp/comp.cpp on a real
# humbucker DI, 32 s, peak -14 dBFS; delay/reverb/doubler/limiter off, Makeup 0 so the change is the compression itself)
COMP_KNOBS = {
    'ko': (('노브', '범위 (기본값)', '하는 일'), [
        ('Threshold', '−60 ~ 0&nbsp;dB (−18)', '이 크기를 넘는 소리부터 줄이기 시작합니다. 낮출수록 더 많은 소리가 눌립니다'),
        ('Ratio', '1 ~ 20 (3)', '넘은 만큼을 몇 분의 1로 줄일지. 3이면 12&nbsp;dB 넘은 소리가 4&nbsp;dB만 넘게 됩니다'),
        ('Attack', '0.1 ~ 100&nbsp;ms (10)', '넘은 소리를 얼마나 빨리 누를지. 짧으면 피킹 첫 순간까지 눌립니다'),
        ('Release', '10 ~ 1000&nbsp;ms (150)', '소리가 작아진 뒤 누르던 손을 얼마나 빨리 뗄지'),
        ('Makeup', '0 ~ 24&nbsp;dB (3)', '눌려서 작아진 만큼 전체 크기를 다시 올립니다'),
    ]),
    'en': (('Knob', 'Range (default)', 'What it does'), [
        ('Threshold', '−60 to 0&nbsp;dB (−18)', 'sound louder than this starts getting turned down. Lower means more of the playing is compressed'),
        ('Ratio', '1 to 20 (3)', 'how much of the overshoot is kept. At 3, a note 12&nbsp;dB over the threshold comes out only 4&nbsp;dB over'),
        ('Attack', '0.1 to 100&nbsp;ms (10)', 'how fast it reacts to a loud note. Short times also squash the first instant of the pick attack'),
        ('Release', '10 to 1000&nbsp;ms (150)', 'how fast it lets go once the sound drops'),
        ('Makeup', '0 to 24&nbsp;dB (3)', 'turns the whole signal back up by what the compression took away'),
    ]),
    'ja': (('つまみ', '範囲（初期値）', '役割'), [
        ('Threshold', '−60〜0&nbsp;dB（−18）', 'この大きさを超えた音から下げ始めます。下げるほど多くの音が圧縮されます'),
        ('Ratio', '1〜20（3）', '超えた分を何分の1にするか。3なら12&nbsp;dB超えた音が4&nbsp;dBだけ超える音になります'),
        ('Attack', '0.1〜100&nbsp;ms（10）', '大きな音にどれだけ速く反応するか。短いとピッキングの最初の瞬間まで潰れます'),
        ('Release', '10〜1000&nbsp;ms（150）', '音が小さくなってから、どれだけ速く元に戻すか'),
        ('Makeup', '0〜24&nbsp;dB（3）', '圧縮で小さくなった分、全体の音量を上げ直します'),
    ]),
}

COMP_ATTACK = {
    'ko': (('Attack', '피킹 첫 순간이 줄어든 양', '전체 평균 음량 변화'), [
        ('1&nbsp;ms', '−7.9&nbsp;dB', '−2.6&nbsp;dB'), ('5&nbsp;ms', '−5.8&nbsp;dB', '−1.6&nbsp;dB'),
        ('10&nbsp;ms (프리셋 값)', '−4.6&nbsp;dB', '−1.1&nbsp;dB'), ('30&nbsp;ms', '−2.5&nbsp;dB', '−0.3&nbsp;dB')]),
    'en': (('Attack', 'Loudest pick attack turned down by', 'Average level change'), [
        ('1&nbsp;ms', '−7.9&nbsp;dB', '−2.6&nbsp;dB'), ('5&nbsp;ms', '−5.8&nbsp;dB', '−1.6&nbsp;dB'),
        ('10&nbsp;ms (preset value)', '−4.6&nbsp;dB', '−1.1&nbsp;dB'), ('30&nbsp;ms', '−2.5&nbsp;dB', '−0.3&nbsp;dB')]),
    'ja': (('Attack', 'ピッキングの最初の瞬間が下がった量', '全体の平均音量の変化'), [
        ('1&nbsp;ms', '−7.9&nbsp;dB', '−2.6&nbsp;dB'), ('5&nbsp;ms', '−5.8&nbsp;dB', '−1.6&nbsp;dB'),
        ('10&nbsp;ms（プリセット値）', '−4.6&nbsp;dB', '−1.1&nbsp;dB'), ('30&nbsp;ms', '−2.5&nbsp;dB', '−0.3&nbsp;dB')]),
}

COMP_THR = {
    'ko': (('Threshold', '평소 줄어드는 양', '가장 많이 줄어든 순간', '세게·약하게 친 곳의 차이'), [
        ('끔', '0&nbsp;dB', '0&nbsp;dB', '13.4&nbsp;dB'),
        ('−20&nbsp;dB (프리셋 값)', '0&nbsp;dB', '4.4&nbsp;dB', '11.2&nbsp;dB'),
        ('−24&nbsp;dB', '0.9&nbsp;dB', '6.8&nbsp;dB', '8.9&nbsp;dB'),
        ('−28&nbsp;dB', '3.2&nbsp;dB', '9.2&nbsp;dB', '6.7&nbsp;dB'),
        ('−32&nbsp;dB', '5.6&nbsp;dB', '11.6&nbsp;dB', '5.9&nbsp;dB')]),
    'en': (('Threshold', 'Typical reduction', 'Most reduction', 'Loud vs soft playing'), [
        ('off', '0&nbsp;dB', '0&nbsp;dB', '13.4&nbsp;dB'),
        ('−20&nbsp;dB (preset value)', '0&nbsp;dB', '4.4&nbsp;dB', '11.2&nbsp;dB'),
        ('−24&nbsp;dB', '0.9&nbsp;dB', '6.8&nbsp;dB', '8.9&nbsp;dB'),
        ('−28&nbsp;dB', '3.2&nbsp;dB', '9.2&nbsp;dB', '6.7&nbsp;dB'),
        ('−32&nbsp;dB', '5.6&nbsp;dB', '11.6&nbsp;dB', '5.9&nbsp;dB')]),
    'ja': (('Threshold', 'ふだん下がる量', '一番下がった瞬間', '強く・弱く弾いた所の差'), [
        ('オフ', '0&nbsp;dB', '0&nbsp;dB', '13.4&nbsp;dB'),
        ('−20&nbsp;dB（プリセット値）', '0&nbsp;dB', '4.4&nbsp;dB', '11.2&nbsp;dB'),
        ('−24&nbsp;dB', '0.9&nbsp;dB', '6.8&nbsp;dB', '8.9&nbsp;dB'),
        ('−28&nbsp;dB', '3.2&nbsp;dB', '9.2&nbsp;dB', '6.7&nbsp;dB'),
        ('−32&nbsp;dB', '5.6&nbsp;dB', '11.6&nbsp;dB', '5.9&nbsp;dB')]),
}

COMP_USES = {
    'ko': (('용도 (프리셋)', 'Threshold', 'Ratio', 'Attack', 'Release', 'Makeup'), [
        ('밝은 크런치 (J-Pop Crunch)', '−20', '2.5', '10', '120', '4'),
        ('16비트 커팅 (J-Rock Cutting)', '−22', '3', '5', '100', '5'),
        ('펑크 리듬 (Funk Rhythm Single-Coil)', '−24', '3', '6', '120', '6'),
        ('서스테인 리드 (Glass Lead)', '−22', '3', '10', '150', '9')]),
    'en': (('Use (preset)', 'Threshold', 'Ratio', 'Attack', 'Release', 'Makeup'), [
        ('Bright crunch (J-Pop Crunch)', '−20', '2.5', '10', '120', '4'),
        ('16th-note cutting (J-Rock Cutting)', '−22', '3', '5', '100', '5'),
        ('Funk rhythm (Funk Rhythm Single-Coil)', '−24', '3', '6', '120', '6'),
        ('Sustained lead (Glass Lead)', '−22', '3', '10', '150', '9')]),
    'ja': (('用途（プリセット）', 'Threshold', 'Ratio', 'Attack', 'Release', 'Makeup'), [
        ('明るいクランチ（J-Pop Crunch）', '−20', '2.5', '10', '120', '4'),
        ('16分カッティング（J-Rock Cutting）', '−22', '3', '5', '100', '5'),
        ('ファンクのリズム（Funk Rhythm Single-Coil）', '−24', '3', '6', '120', '6'),
        ('サステインのあるリード（Glass Lead）', '−22', '3', '10', '150', '9')]),
}

P[('comp', 'ko')] = dict(
    title='기타 컴프레서 원리와 세팅법: Threshold·Ratio·Attack 쉽게 정리 | DjentForge',
    desc='기타 컴프레서가 하는 일을 쉽게 풀고, Threshold·Ratio·Attack·Release·Makeup 세팅법을 실제 기타 DI로 잰 수치와 함께 정리했습니다. 크런치, 커팅, 펑크, 리드 시작값 포함.',
    h1='기타 컴프레서의 원리와 세팅법',
    about=['기타 컴프레서', '컴프레서 세팅', '컴프레서 원리', 'Threshold Ratio Attack Release', '기타 앰프 플러그인'],
    tldr=['컴프레서는 <b>자동으로 볼륨을 내려 주는 손</b>입니다. 소리가 Threshold를 넘으면 넘은 만큼을 Ratio로 나눠 줄이고, 줄어든 만큼은 Makeup으로 다시 올립니다.',
          '결과적으로 세게 친 음과 약하게 친 음의 차이가 줄어듭니다. 실제 기타 DI로 재 보니 크런치 프리셋에서 Threshold를 −28&nbsp;dB까지 내리면 그 차이가 13.4&nbsp;dB에서 6.7&nbsp;dB로 줄었습니다.',
          'Attack이 짧을수록 피킹의 "탁" 하는 첫 순간까지 눌립니다. 1&nbsp;ms면 7.9&nbsp;dB, 30&nbsp;ms면 2.5&nbsp;dB 눌렸습니다. 어택을 살리려면 10~30&nbsp;ms가 시작점입니다.',
          '하이게인 톤은 앰프가 이미 많이 눌러 줍니다. 컴프레서는 클린·크런치·커팅에서 효과가 크고, 젠트 리듬에서는 꺼 두는 경우가 많습니다.'],
    body='''
  <h2>1. 컴프레서는 "자동 볼륨 손"</h2>
  <p>기타를 치다 보면 세게 친 음은 튀어나오고, 약하게 친 음이나 고스트 노트는 묻힙니다. 녹음 엔지니어가 페이더를 잡고 큰 소리가 나올 때마다 살짝 내려 주면 고르게 들리겠죠. 컴프레서는 이 일을 자동으로, 아주 빠르게 해 주는 장치입니다.</p>
  <p>정리하면 순서는 이렇습니다.</p>
  <ol>
    <li>소리가 <b>Threshold</b>보다 커지면</li>
    <li>넘은 만큼을 <b>Ratio</b>로 나눈 만큼만 남기고 줄입니다.</li>
    <li>얼마나 빨리 누를지는 <b>Attack</b>, 얼마나 빨리 놓을지는 <b>Release</b>가 정합니다.</li>
    <li>큰 소리가 줄어서 전체가 작아진 만큼 <b>Makeup</b>으로 다시 올립니다.</li>
  </ol>
  <p>큰 음은 내려가고 작은 음은 그대로인 상태에서 전체를 다시 올리니, 결과적으로 <b>작은 음이 올라온 것처럼</b> 들립니다. 컴프레서를 걸면 "서스테인이 길어진다", "고스트 노트가 들린다"고 하는 이유가 이것입니다.</p>

  <h2>2. 다섯 개 노브</h2>
  @@COMPKNOBS@@
  <p>숫자로 한 번 계산해 보면 감이 옵니다. Threshold −20&nbsp;dB, Ratio 2.5에 피크 −6&nbsp;dB짜리 소리가 들어오면 14&nbsp;dB를 넘은 셈입니다. 14를 2.5로 나누면 5.6이니 출력은 약 −14&nbsp;dB가 되고, 이 소리는 8&nbsp;dB쯤 눌린 겁니다. 플러그인 코드에 같은 사인파를 넣어 보면 −13.8&nbsp;dB가 나옵니다.</p>
  <p>DjentForge의 Attack과 Release 값은 "거의 다 따라잡는 데 걸리는 시간"입니다. 그래서 같은 10&nbsp;ms라도 시간 상수로 표시하는 다른 컴프레서보다 반응이 빠른 편입니다. 다른 장비에서 쓰던 값을 옮길 때는 Attack을 조금 길게 잡아 보세요.</p>

  <h2>3. Attack: 피킹의 "탁"을 남길지 누를지</h2>
  <p>실제 험버커 기타 DI(32초, 피크 약 −14&nbsp;dBFS)를 J-Pop Crunch 프리셋에 넣고 Attack만 바꿔 쟀습니다. 딜레이·리버브는 끄고 Makeup은 0으로 둬서 컴프레서가 줄인 양만 보이게 했습니다.</p>
  @@COMPATTACK@@
  <p>Attack 1&nbsp;ms에서는 피킹 첫 순간이 7.9&nbsp;dB 눌려서 소리가 둥글고 납작해집니다. 30&nbsp;ms면 첫 순간은 거의 지나가고, 그 뒤에 울리는 부분만 눌립니다. 커팅처럼 어택이 중요한 연주는 5~10&nbsp;ms, 어택이 너무 튀어서 거슬릴 때만 1~3&nbsp;ms로 줄이세요.</p>
  <p><b>Release</b>는 100~150&nbsp;ms가 무난합니다. 너무 짧으면(10~30&nbsp;ms) 음이 울리는 동안 볼륨이 출렁이고, 너무 길면(500&nbsp;ms 이상) 다음 음이 나올 때까지 눌린 채로 남아 다음 피킹이 작아집니다.</p>

  <h2>4. Threshold: 입력 크기에 맞춰야 일합니다</h2>
  <p>컴프레서는 Threshold를 넘은 소리만 건드립니다. 그래서 같은 프리셋이라도 <b>기타와 오디오 인터페이스에서 들어오는 크기</b>에 따라 일하는 양이 크게 다릅니다. 위와 같은 DI와 J-Pop Crunch에서 Threshold만 바꿔 봤습니다.</p>
  @@COMPTHR@@
  <p>이 DI에서는 프리셋 값 −20&nbsp;dB면 세게 친 순간에만 살짝 눌리고(평소 0&nbsp;dB), −28&nbsp;dB쯤 내려야 세게·약하게 친 곳의 차이가 절반으로 줄었습니다. 같은 DI를 8&nbsp;dB 크게 넣으면 프리셋 값 그대로도 차이가 13.0&nbsp;dB에서 7.5&nbsp;dB로 줄었습니다.</p>
  <p>DjentForge의 컴프레서에는 압축량 미터가 없습니다(화면의 GAIN REDUCTION 미터는 레조넌스 억제용입니다). 그러니 <b>Threshold를 한 칸씩 내리면서 컴프레서를 껐다 켜 보세요.</b> 켰을 때 세게 친 음이 덜 튀고 약한 음이 더 들리기 시작하는 지점이 시작점이고, 거기서 2~4&nbsp;dB 더 내리면 확실히 걸린 소리가 됩니다. 싱글 픽업이나 출력이 낮은 기타라면 −30&nbsp;dB 아래까지 내려야 할 수도 있습니다.</p>

  <h2>5. 하이게인에는 컴프레서가 덜 필요한 이유</h2>
  <p>게인을 많이 올린 앰프는 그 자체가 강한 컴프레서입니다. 같은 DI로 재 보면 컴프레서를 끈 상태에서도 세게·약하게 친 곳의 차이가 크런치(J-Pop Crunch)는 13.4&nbsp;dB인데, 하이게인 리드(Glass Lead)는 3.3&nbsp;dB밖에 안 됩니다. 이미 거의 평평한 소리입니다.</p>
  <p>Glass Lead는 그 위에 컴프레서를 한 번 더 걸어서 평소 12.5&nbsp;dB 정도를 누르고, Makeup 9&nbsp;dB로 다시 올립니다. 리드를 길게 끌기 위한 세팅입니다. 젠트 리듬처럼 팜뮤트의 "쿵" 하는 어택이 중요한 소리에 이렇게 걸면 어택이 묻히므로, DjentForge의 젠트 리듬 프리셋은 컴프레서를 꺼 두었습니다.</p>

  <h2>6. 상황별 시작값</h2>
  @@COMPUSES@@
  <p>DjentForge에 들어 있는 프리셋의 실제 값입니다. 위에서 잰 DI(피크 약 −14&nbsp;dBFS)를 8&nbsp;dB 크게, 즉 피크 −6&nbsp;dBFS 근처로 넣으면 J-Pop Crunch는 프리셋 값 그대로도 잘 걸렸습니다. 입력이 그보다 작으면 4장의 방법대로 Threshold를 더 내려 주세요. 특히 펑크 프리셋은 클린에 가까운 톤이라 컴프레서에 들어가는 소리가 더 작아서, 같은 DI에서는 −32~−36&nbsp;dB까지 내려야 눌리기 시작했습니다(−36&nbsp;dB에서 세게·약하게 친 곳의 차이 13.3&nbsp;dB → 8.2&nbsp;dB).</p>
  <ul>
    <li><b>크런치·코드 반주</b>: Ratio 2~3, Attack 10&nbsp;ms. 코드가 고르게 들리고 어택은 남습니다.</li>
    <li><b>커팅·펑크</b>: Attack 5~6&nbsp;ms, Release 100~120&nbsp;ms. 뮤트한 스트로크가 묻히지 않게 해 줍니다.</li>
    <li><b>리드</b>: Ratio 3 이상, Threshold를 충분히 내려서 음이 길게 남게 합니다.</li>
    <li><b>젠트·하이게인 리듬</b>: 끄고 시작하세요. 앰프가 이미 누르고 있습니다.</li>
  </ul>

  <h2>7. 자주 하는 실수</h2>
  <ul>
    <li><b>커진 소리를 좋은 소리로 착각</b>: Makeup을 올리면 켰을 때 소리가 커져서 더 좋게 들립니다. 껐다 켰을 때 크기가 비슷하도록 Makeup을 맞춘 다음 비교하세요.</li>
    <li><b>Ratio를 너무 높게</b>: 같은 DI에서 Ratio를 2.5에서 8로 올려도 차이는 11.2&nbsp;dB에서 10.5&nbsp;dB로 조금밖에 안 줄었습니다. 더 누르고 싶으면 Ratio보다 Threshold를 먼저 내리세요.</li>
    <li><b>잡음까지 올라옴</b>: 컴프레서와 Makeup은 작은 소리도 같이 올리므로, 연주를 멈췄을 때 험과 잡음도 커집니다. <a href="../djent-noise-gate/">노이즈 게이트</a>를 같이 맞추세요.</li>
    <li><b>DAW에서 앰프 앞에 또 컴프레서</b>: 앰프 플러그인 앞에서 DI를 누르면 앰프의 게인과 게이트가 반응하는 방식이 바뀝니다. 앞에 두는 컴프레서는 아주 약하게만 쓰세요.</li>
  </ul>
  <p>DjentForge 안에서 컴프레서는 캐비닛 다음, 딜레이·리버브 앞에 있습니다. 앰프 앞에서 톤을 만드는 페달은 <a href="../overdrive-settings/">오버드라이브 세팅 가이드</a>에, 앰프와 캐비닛까지 이어지는 순서는 <a href="../djent-tone-guide/">젠트 톤 가이드</a>에 있습니다.</p>
''')

P[('comp', 'en')] = dict(
    title='Guitar Compressor Settings: Threshold, Ratio, Attack | DjentForge',
    desc='What a guitar compressor does, in plain words, and how to set Threshold, Ratio, Attack, Release and Makeup, with numbers measured on a real guitar DI.',
    h1='Guitar compressor: how it works and how to set it',
    about=['guitar compressor', 'compressor settings', 'how a compressor works', 'threshold ratio attack release', 'amp sim plugin'],
    tldr=['A compressor is <b>an automatic hand on the volume fader</b>. When the sound goes over the Threshold, it turns the overshoot down by the Ratio, and Makeup turns everything back up.',
          'The result: loud and soft notes end up closer together. On a real guitar DI through a crunch preset, lowering the Threshold to −28&nbsp;dB cut the loud-to-soft difference from 13.4&nbsp;dB to 6.7&nbsp;dB.',
          'The shorter the Attack, the more of the pick "click" gets squashed: 7.9&nbsp;dB at 1&nbsp;ms, 2.5&nbsp;dB at 30&nbsp;ms. Start at 10–30&nbsp;ms to keep the attack.',
          'A high-gain amp already compresses hard. A compressor helps most on clean, crunch and cutting rhythm parts; for djent rhythm it is usually left off.'],
    body='''
  <h2>1. A compressor is an automatic volume hand</h2>
  <p>When you play, hard-picked notes jump out and soft notes or ghost notes get lost. If an engineer rode the fader and pulled it down a little on every loud note, the part would sound even. A compressor does exactly that, automatically and very fast.</p>
  <p>Step by step:</p>
  <ol>
    <li>when the sound gets louder than the <b>Threshold</b>,</li>
    <li>the overshoot is divided by the <b>Ratio</b>;</li>
    <li><b>Attack</b> sets how fast it clamps down, <b>Release</b> how fast it lets go;</li>
    <li>since the loud parts got quieter, <b>Makeup</b> turns the whole signal back up.</li>
  </ol>
  <p>Loud notes come down, soft notes stay, and then everything goes back up, so it sounds as if <b>the soft notes came up</b>. That's why people say a compressor "adds sustain" and "brings out ghost notes".</p>

  <h2>2. The five knobs</h2>
  @@COMPKNOBS@@
  <p>One worked example makes it click. Threshold −20&nbsp;dB, Ratio 2.5, and a note peaking at −6&nbsp;dB: it is 14&nbsp;dB over. 14 divided by 2.5 is 5.6, so it comes out at about −14&nbsp;dB, turned down by roughly 8&nbsp;dB. The same sine wave through the plugin's code comes out at −13.8&nbsp;dB.</p>
  <p>In DjentForge, the Attack and Release values are the time to catch up almost completely. A "10&nbsp;ms" attack here reacts faster than on compressors that label the knob with a time constant, so when you copy settings from other gear, try a slightly longer Attack.</p>

  <h2>3. Attack: keep the pick click or squash it</h2>
  <p>I fed a real humbucker DI (32 seconds, peaks around −14&nbsp;dBFS) through the J-Pop Crunch preset and changed only the Attack. Delay and reverb were off and Makeup was 0, so the numbers show only what the compressor took away.</p>
  @@COMPATTACK@@
  <p>At 1&nbsp;ms the first instant of each pick stroke loses 7.9&nbsp;dB, so the sound gets round and flat. At 30&nbsp;ms the click mostly gets through and only the ringing part after it is turned down. For parts where the attack matters, like cutting rhythm, use 5–10&nbsp;ms; go down to 1–3&nbsp;ms only when the attack is too spiky.</p>
  <p><b>Release</b> at 100–150&nbsp;ms is a safe start. Too short (10–30&nbsp;ms) and the volume wobbles while a note rings; too long (500&nbsp;ms and up) and it is still clamped when the next note arrives, so that note comes out smaller.</p>

  <h2>4. Threshold: it has to match your input level</h2>
  <p>A compressor only touches sound above the Threshold, so the same preset does very different amounts of work depending on <b>how hot your guitar and interface are</b>. Same DI, J-Pop Crunch, Threshold only:</p>
  @@COMPTHR@@
  <p>With this DI, the preset's −20&nbsp;dB only touched the hardest hits (0&nbsp;dB most of the time). It took about −28&nbsp;dB to halve the loud-to-soft difference. Played 8&nbsp;dB hotter, the same DI got from 13.0&nbsp;dB down to 7.5&nbsp;dB at the preset value.</p>
  <p>DjentForge's compressor has no gain-reduction meter (the GAIN REDUCTION meter on screen belongs to the resonance suppressor), so <b>lower the Threshold a step at a time and switch the compressor on and off.</b> The point where hard notes stop jumping out and soft notes start to come through is your starting point; 2–4&nbsp;dB below that is clearly compressed. With single coils or a low-output guitar you may need to go below −30&nbsp;dB.</p>

  <h2>5. Why high gain needs less compression</h2>
  <p>An amp with a lot of gain is a strong compressor in itself. With the same DI and the compressor off, the loud-to-soft difference is 13.4&nbsp;dB on the crunch preset (J-Pop Crunch) but only 3.3&nbsp;dB on the high-gain lead (Glass Lead). It's already nearly flat.</p>
  <p>Glass Lead adds a compressor on top anyway, taking off about 12.5&nbsp;dB most of the time and bringing it back with 9&nbsp;dB of Makeup, so long notes keep singing. Do that to a djent rhythm and the thump of the palm mute disappears, which is why DjentForge's djent rhythm presets leave the compressor off.</p>

  <h2>6. Starting values by use</h2>
  @@COMPUSES@@
  <p>These are the actual values in DjentForge's presets. With the DI above played 8&nbsp;dB hotter, peaking near −6&nbsp;dBFS, J-Pop Crunch compressed well at its preset value. If your input is lower than that, bring the Threshold down as in section 4. The funk presets in particular are close to clean and send a quieter signal to the compressor; with the same DI they only started compressing at −32 to −36&nbsp;dB (at −36&nbsp;dB the loud-to-soft difference went from 13.3&nbsp;dB to 8.2&nbsp;dB).</p>
  <ul>
    <li><b>Crunch and chord parts</b>: Ratio 2–3, Attack 10&nbsp;ms. Chords sit evenly and the attack survives.</li>
    <li><b>Cutting and funk</b>: Attack 5–6&nbsp;ms, Release 100–120&nbsp;ms, so muted strokes don't disappear.</li>
    <li><b>Lead</b>: Ratio 3 or more, Threshold low enough that notes hang on.</li>
    <li><b>Djent and high-gain rhythm</b>: start with it off. The amp is already compressing.</li>
  </ul>

  <h2>7. Common mistakes</h2>
  <ul>
    <li><b>Louder sounds better</b>: with Makeup up, switching the compressor on also makes things louder, which always sounds "better". Match the level with Makeup before you compare.</li>
    <li><b>Too much Ratio</b>: raising Ratio from 2.5 to 8 on the same DI only moved the loud-to-soft difference from 11.2&nbsp;dB to 10.5&nbsp;dB. To compress more, lower the Threshold first.</li>
    <li><b>Noise comes up too</b>: compression plus Makeup lifts quiet sound as well, including hum and hiss when you stop playing. Set the <a href="../djent-noise-gate-settings/">noise gate</a> along with it.</li>
    <li><b>Another compressor in front of the amp in your DAW</b>: squashing the DI before the amp sim changes how its gain and gate react. Keep any compressor in front very light.</li>
  </ul>
  <p>Inside DjentForge the compressor sits after the cabinet and before delay and reverb. The pedal that shapes tone in front of the amp is covered in the <a href="../overdrive-settings/">overdrive settings guide</a>, and the order from amp to cabinet in the <a href="../tight-djent-rhythm-tone/">tight djent rhythm tone</a> note.</p>
''')

P[('comp', 'ja')] = dict(
    title='ギターのコンプレッサーの仕組みと設定：Threshold・Ratio・Attackをやさしく解説 | DjentForge',
    desc='ギター用コンプレッサーが何をしているかをやさしく説明し、Threshold・Ratio・Attack・Release・Makeupの設定を実際のギターDIで測った数値と一緒にまとめました。',
    h1='ギターのコンプレッサーの仕組みと設定',
    about=['ギター コンプレッサー', 'コンプレッサー 設定', 'コンプレッサー 仕組み', 'Threshold Ratio Attack Release', 'ギターアンプ プラグイン'],
    tldr=['コンプレッサーは<b>自動で音量を下げてくれる手</b>です。音がThresholdを超えると、超えた分をRatioで割って小さくし、小さくなった分はMakeupで上げ直します。',
          '結果として、強く弾いた音と弱く弾いた音の差が縮まります。実際のギターDIで測ると、クランチのプリセットでThresholdを−28&nbsp;dBまで下げたら、その差が13.4&nbsp;dBから6.7&nbsp;dBになりました。',
          'Attackが短いほど、ピッキングの「カッ」という最初の瞬間まで潰れます。1&nbsp;msで7.9&nbsp;dB、30&nbsp;msで2.5&nbsp;dB下がりました。アタックを残すなら10〜30&nbsp;msから。',
          'ハイゲインの音はアンプがすでに強く圧縮しています。コンプが効くのはクリーン・クランチ・カッティングで、ジェントのリズムではオフにすることが多いです。'],
    body='''
  <h2>1. コンプレッサーは「自動の音量の手」</h2>
  <p>弾いていると、強く弾いた音は飛び出し、弱い音やゴーストノートは埋もれます。エンジニアがフェーダーを持って大きな音のたびに少し下げてあげれば、揃って聞こえますよね。コンプレッサーはそれを自動で、とても速くやってくれる装置です。</p>
  <p>順番に書くとこうなります。</p>
  <ol>
    <li>音が<b>Threshold</b>より大きくなったら、</li>
    <li>超えた分を<b>Ratio</b>で割った分だけ残して下げます。</li>
    <li>どれだけ速く押さえるかは<b>Attack</b>、どれだけ速く離すかは<b>Release</b>で決まります。</li>
    <li>大きな音が下がって全体が小さくなった分を<b>Makeup</b>で上げ直します。</li>
  </ol>
  <p>大きな音は下がり、小さな音はそのままの状態で全体を上げるので、結果として<b>小さな音が持ち上がったように</b>聞こえます。コンプをかけると「サステインが伸びる」「ゴーストノートが聞こえる」と言われるのはこのためです。</p>

  <h2>2. 5つのつまみ</h2>
  @@COMPKNOBS@@
  <p>一度数字で計算してみると感覚がつかめます。Threshold −20&nbsp;dB、Ratio 2.5で、ピーク−6&nbsp;dBの音が入ると14&nbsp;dB超えています。14を2.5で割ると5.6なので、出力は約−14&nbsp;dB。この音は8&nbsp;dBほど下げられたことになります。プラグインのコードに同じサイン波を入れると−13.8&nbsp;dBになりました。</p>
  <p>DjentForgeのAttackとReleaseの値は「ほぼ追いつくまでの時間」です。同じ10&nbsp;msでも、時定数で表示するほかのコンプより反応が速めです。ほかの機材の設定を移すときは、Attackを少し長めにしてみてください。</p>

  <h2>3. Attack：ピッキングの「カッ」を残すか潰すか</h2>
  <p>実際のハムバッカーのギターDI（32秒、ピーク約−14&nbsp;dBFS）をJ-Pop Crunchプリセットに入れ、Attackだけを変えて測りました。ディレイ・リバーブはオフ、Makeupは0にして、コンプが下げた量だけが見えるようにしています。</p>
  @@COMPATTACK@@
  <p>Attack 1&nbsp;msでは、ピッキングの最初の瞬間が7.9&nbsp;dB下がり、音が丸く平たくなります。30&nbsp;msなら最初の瞬間はほぼ通り抜け、その後に鳴っている部分だけが下がります。カッティングのようにアタックが大事な演奏は5〜10&nbsp;ms、アタックが尖りすぎて耳につくときだけ1〜3&nbsp;msにしてください。</p>
  <p><b>Release</b>は100〜150&nbsp;msが無難です。短すぎる（10〜30&nbsp;ms）と音が鳴っている間に音量が揺れ、長すぎる（500&nbsp;ms以上）と次の音が来ても押さえたままになり、次のピッキングが小さくなります。</p>

  <h2>4. Threshold：入力の大きさに合わせないと働きません</h2>
  <p>コンプはThresholdを超えた音にしか触りません。だから同じプリセットでも、<b>ギターとオーディオインターフェースから入ってくる大きさ</b>によって働く量が大きく変わります。上と同じDIとJ-Pop Crunchで、Thresholdだけを変えてみました。</p>
  @@COMPTHR@@
  <p>このDIでは、プリセット値の−20&nbsp;dBだと強く弾いた瞬間に少し下がるだけ（ふだんは0&nbsp;dB）で、−28&nbsp;dBくらいまで下げてやっと強弱の差が半分になりました。同じDIを8&nbsp;dB大きく入れると、プリセット値のままでも差が13.0&nbsp;dBから7.5&nbsp;dBに縮まりました。</p>
  <p>DjentForgeのコンプには圧縮量のメーターがありません（画面のGAIN REDUCTIONメーターはレゾナンス抑制用です）。<b>Thresholdを少しずつ下げながら、コンプをオン・オフして比べてください。</b>オンにしたとき強い音が飛び出さなくなり、弱い音が聞こえ始めるところが出発点で、そこから2〜4&nbsp;dB下げるとはっきりかかった音になります。シングルコイルや出力の低いギターなら、−30&nbsp;dBより下まで必要なこともあります。</p>

  <h2>5. ハイゲインにコンプがあまり要らない理由</h2>
  <p>ゲインを上げたアンプは、それ自体が強いコンプレッサーです。同じDIでコンプをオフにして測っても、強弱の差はクランチ（J-Pop Crunch）が13.4&nbsp;dBなのに、ハイゲインのリード（Glass Lead）は3.3&nbsp;dBしかありません。すでにほぼ平らな音です。</p>
  <p>Glass Leadはその上にさらにコンプをかけて、ふだん12.5&nbsp;dBほど下げ、Makeup 9&nbsp;dBで上げ直しています。リードを長く伸ばすための設定です。ジェントのリズムのようにブリッジミュートの「ズン」というアタックが大事な音にこれをかけるとアタックが埋もれるので、DjentForgeのジェント用リズムプリセットはコンプをオフにしています。</p>

  <h2>6. 用途別の出発点</h2>
  @@COMPUSES@@
  <p>DjentForgeに入っているプリセットの実際の値です。上で測ったDI（ピーク約−14&nbsp;dBFS）を8&nbsp;dB大きく、つまりピーク−6&nbsp;dBFS近くで入れると、J-Pop Crunchはプリセット値のままでもしっかりかかりました。入力がそれより小さければ、4章の方法でThresholdをさらに下げてください。特にファンクのプリセットはクリーンに近い音なのでコンプに入る音がさらに小さく、同じDIでは−32〜−36&nbsp;dBまで下げてやっとかかり始めました（−36&nbsp;dBで強弱の差13.3&nbsp;dB → 8.2&nbsp;dB）。</p>
  <ul>
    <li><b>クランチ・コードのバッキング</b>：Ratio 2〜3、Attack 10&nbsp;ms。コードが揃って聞こえ、アタックも残ります。</li>
    <li><b>カッティング・ファンク</b>：Attack 5〜6&nbsp;ms、Release 100〜120&nbsp;ms。ミュートしたストロークが埋もれません。</li>
    <li><b>リード</b>：Ratio 3以上、Thresholdを十分下げて音が長く残るようにします。</li>
    <li><b>ジェント・ハイゲインのリズム</b>：オフから始めてください。アンプがすでに圧縮しています。</li>
  </ul>

  <h2>7. よくある失敗</h2>
  <ul>
    <li><b>大きくなった音を良い音と勘違い</b>：Makeupを上げると、オンにしたとき音が大きくなって良く聞こえます。オン・オフで音量が揃うようにMakeupを合わせてから比べてください。</li>
    <li><b>Ratioを上げすぎ</b>：同じDIでRatioを2.5から8にしても、強弱の差は11.2&nbsp;dBから10.5&nbsp;dBにしか縮まりませんでした。もっと圧縮したいなら、RatioよりThresholdを先に下げてください。</li>
    <li><b>ノイズまで持ち上がる</b>：コンプとMakeupは小さな音も一緒に上げるので、弾くのを止めたときのハムやノイズも大きくなります。<a href="../djent-noise-gate/">ノイズゲート</a>も一緒に合わせてください。</li>
    <li><b>DAWでアンプの前にもう一台コンプ</b>：アンプシミュの前でDIを潰すと、アンプのゲインやゲートの反応が変わります。前に置くコンプはごく軽くにしてください。</li>
  </ul>
  <p>DjentForgeの中では、コンプはキャビネットの後、ディレイ・リバーブの前にあります。アンプの前で音を作るペダルは<a href="../overdrive-settings/">オーバードライブの設定</a>に、アンプからキャビネットまでの順番は<a href="../djent-tone-guide/">ジェントの音作りガイド</a>にあります。</p>
''')


# ---------------------------------------------------------------- how a noise gate works (2026-12-22)
# Numbers were measured by running the plugin's own Source/DSP/NoiseGate.h and the full Processor on a
# real humbucker DI (di_site.wav, guitar on channel 1; first 2 s = hands-off silence, -92 dB RMS).
# Hysteresis comparison: the same detector code with the 4 dB hysteresis set to 0 (scratchpad gate.cpp).

GH_GAP = {
    'ko': (('신호', '연주할 때', '쉬는 순간 (잡음)', '둘의 차이'), [
        ('기타 DI (앰프 전)', '−26&nbsp;dB', '−92&nbsp;dB', '66&nbsp;dB'),
        ('Modern Djent Rhythm 통과 후', '−15.5&nbsp;dB', '−66&nbsp;dB', '50&nbsp;dB'),
        ('Thall 8-String 통과 후', '−15&nbsp;dB', '−49&nbsp;dB', '34&nbsp;dB'),
        ('같은 프리셋 + 게이트 켬', '−15&nbsp;dB', '측정 불가 수준', '—')]),
    'en': (('Signal', 'While playing', 'In the silence (noise)', 'Gap'), [
        ('Guitar DI (before the amp)', '−26&nbsp;dB', '−92&nbsp;dB', '66&nbsp;dB'),
        ('After Modern Djent Rhythm', '−15.5&nbsp;dB', '−66&nbsp;dB', '50&nbsp;dB'),
        ('After Thall 8-String', '−15&nbsp;dB', '−49&nbsp;dB', '34&nbsp;dB'),
        ('Same presets, gate on', '−15&nbsp;dB', 'below measurement', '—')]),
    'ja': (('信号', '弾いているとき', '止めている間（ノイズ）', '差'), [
        ('ギターのDI（アンプの前）', '−26&nbsp;dB', '−92&nbsp;dB', '66&nbsp;dB'),
        ('Modern Djent Rhythmを通した後', '−15.5&nbsp;dB', '−66&nbsp;dB', '50&nbsp;dB'),
        ('Thall 8-Stringを通した後', '−15&nbsp;dB', '−49&nbsp;dB', '34&nbsp;dB'),
        ('同じプリセット＋ゲートオン', '−15&nbsp;dB', '測れないほど小さい', '—')]),
}

GH_REL = {
    'ko': (('Release', '−20&nbsp;dB까지', '−40&nbsp;dB까지', '−60&nbsp;dB까지'), [
        ('20&nbsp;ms', '97&nbsp;ms', '143&nbsp;ms', '190&nbsp;ms'),
        ('30&nbsp;ms (Thall 8-String)', '120&nbsp;ms', '189&nbsp;ms', '259&nbsp;ms'),
        ('45&nbsp;ms (기본값)', '155&nbsp;ms', '259&nbsp;ms', '364&nbsp;ms'),
        ('120&nbsp;ms (Glass Lead)', '328&nbsp;ms', '604&nbsp;ms', '884&nbsp;ms')]),
    'en': (('Release', 'down 20&nbsp;dB', 'down 40&nbsp;dB', 'down 60&nbsp;dB'), [
        ('20&nbsp;ms', '97&nbsp;ms', '143&nbsp;ms', '190&nbsp;ms'),
        ('30&nbsp;ms (Thall 8-String)', '120&nbsp;ms', '189&nbsp;ms', '259&nbsp;ms'),
        ('45&nbsp;ms (default)', '155&nbsp;ms', '259&nbsp;ms', '364&nbsp;ms'),
        ('120&nbsp;ms (Glass Lead)', '328&nbsp;ms', '604&nbsp;ms', '884&nbsp;ms')]),
    'ja': (('Release', '−20&nbsp;dBまで', '−40&nbsp;dBまで', '−60&nbsp;dBまで'), [
        ('20&nbsp;ms', '97&nbsp;ms', '143&nbsp;ms', '190&nbsp;ms'),
        ('30&nbsp;ms（Thall 8-String）', '120&nbsp;ms', '189&nbsp;ms', '259&nbsp;ms'),
        ('45&nbsp;ms（初期値）', '155&nbsp;ms', '259&nbsp;ms', '364&nbsp;ms'),
        ('120&nbsp;ms（Glass Lead）', '328&nbsp;ms', '604&nbsp;ms', '884&nbsp;ms')]),
}

P[('gatehow', 'ko')] = dict(
    title='노이즈 게이트 원리: 기타 잡음이 커지는 이유와 게이트가 열리고 닫히는 방식 | DjentForge',
    desc='노이즈 게이트가 어떻게 잡음을 끊는지 쉽게 풀었습니다. 게인을 올리면 잡음이 커지는 이유, 스레시홀드·히스테리시스·홀드·릴리즈·키 필터의 원리를 실제 기타 DI로 잰 수치와 함께 설명합니다.',
    h1='노이즈 게이트의 원리',
    about=['노이즈 게이트 원리', '노이즈 게이트', '기타 잡음', '히스테리시스', '기타 앰프 플러그인'],
    tldr=['노이즈 게이트는 <b>소리가 작아지면 닫히는 자동 문</b>입니다. 연주할 때는 열려 있고, 손을 멈춰 소리가 Threshold 아래로 내려가면 닫혀서 그 사이의 잡음을 끊습니다.',
          '게인을 올리면 잡음이 커지는 이유: 앰프는 큰 소리보다 작은 소리를 훨씬 많이 키웁니다. 실제 기타 DI에서 연주와 무음의 차이는 66&nbsp;dB였는데, 하이게인 프리셋을 지나면 34~50&nbsp;dB로 줄었습니다.',
          '그래서 게이트는 차이가 큰 <b>앰프 앞의 깨끗한 DI를 듣고</b> 판단하는 게 유리합니다. DjentForge는 DI로 판단하고 앰프 앞과 뒤에 같은 열림·닫힘을 겁니다.',
          '열리는 문턱과 닫히는 문턱을 다르게 두는 <b>히스테리시스</b>가 없으면, 줄어드는 음에서 게이트가 떨듯이 열렸다 닫힙니다. 같은 코드에서 히스테리시스만 빼 보니 한 음에서 23번 여닫혔습니다.'],
    body='''
  <h2>1. 잡음은 왜 게인을 올리면 커질까</h2>
  <p>기타 케이블에는 연주하지 않을 때도 작은 잡음이 흐릅니다. 픽업이 주변 전기를 주워 오는 험, 오디오 인터페이스의 아주 작은 히스 같은 것들입니다. 클린 톤에서는 거의 안 들리는데, 게인을 올리면 갑자기 "쉬이—" 하고 커집니다.</p>
  <p>이유는 디스토션이 하는 일에 있습니다. 하이게인 앰프는 신호를 크게 키운 뒤 위를 눌러 찌그러뜨립니다. 큰 소리는 이미 천장에 닿아서 더 커질 수 없지만, 작은 소리는 천장에 닿지 않으니 키운 만큼 그대로 커집니다. 결국 <b>큰 소리와 작은 소리의 차이가 줄어들고</b>, 잡음은 연주 소리에 가깝게 올라옵니다.</p>
  <p>실제 험버커 기타 DI(32초)를 DjentForge에 넣고 잰 값입니다. "쉬는 순간"은 녹음 시작 2초 동안 손을 떼고 있던 부분입니다.</p>
  @@GHGAP@@
  <p>앰프를 지나면서 연주 소리는 10&nbsp;dB쯤 커졌지만, 잡음은 26~43&nbsp;dB나 커졌습니다. 8현용 Thall 8-String처럼 게인이 많은 프리셋일수록 차이가 더 줄어듭니다. 이 DI는 조용한 환경에서 녹음해서 잡음이 아주 작은 편이고, 줄에 손을 얹고 있거나 싱글 픽업이면 잡음은 더 커집니다.</p>

  <h2>2. 게이트는 "소리가 작아지면 닫히는 문"</h2>
  <p>노이즈 게이트는 계속 소리 크기를 듣다가 아래처럼 움직입니다.</p>
  <ol>
    <li><b>듣기</b>: 들어오는 소리의 크기(엔벨로프)를 계속 잽니다. DjentForge는 이 값이 올라갈 때는 0.05&nbsp;ms 만에 따라가고, 내려갈 때는 8&nbsp;ms 정도에 걸쳐 따라갑니다. 피킹은 바로 잡고, 파형이 0을 지나는 순간마다 닫히지는 않게 하려는 것입니다.</li>
    <li><b>열기</b>: 크기가 <b>Threshold</b>를 넘으면 문을 엽니다. 얼마나 빨리 여는지가 <b>Attack</b>입니다.</li>
    <li><b>버티기</b>: 소리가 작아져도 <b>Hold</b> 시간만큼은 열어 둡니다.</li>
    <li><b>닫기</b>: 그다음 <b>Release</b>에 걸쳐 소리를 줄입니다. 얼마나 줄일지는 <b>Range</b>입니다. −90&nbsp;dB면 사실상 무음입니다.</li>
  </ol>
  <p>중요한 점이 하나 있습니다. 게이트는 <b>연주하는 동안 섞인 잡음은 지우지 못합니다.</b> 문이 열려 있으면 기타와 잡음이 같이 지나갑니다. 게이트가 하는 일은 "쉬는 순간"을 조용하게 만드는 것뿐입니다. 연주 중에도 험이 거슬리면 케이블, 접지, 픽업 쪽을 먼저 확인하세요.</p>

  <h2>3. 히스테리시스: 여는 문턱과 닫는 문턱이 다른 이유</h2>
  <p>음이 천천히 줄어들다가 Threshold 근처를 지나가면, 소리 크기가 문턱 위아래로 조금씩 흔들립니다. 문턱이 하나뿐이면 게이트가 그때마다 열렸다 닫혔다 하면서 "드르륵" 끊기는 소리가 납니다. 이것을 채터링이라고 합니다.</p>
  <p>그래서 대부분의 게이트는 여는 문턱보다 닫는 문턱을 조금 낮게 둡니다. DjentForge는 Threshold에서 열리고 <b>그보다 4&nbsp;dB 낮아져야</b> 닫힙니다. 잡음이 섞인 채 줄어드는 110&nbsp;Hz 음을 Threshold −58&nbsp;dB로 테스트해 보니, 이 4&nbsp;dB를 0으로 바꾼 버전은 23번 여닫혔고 원래 코드는 1번 닫혔습니다.</p>
  <p>Hold도 같은 역할을 거듭니다. 문을 닫기 전에 조금 기다려 주니, 짧게 흔들리는 순간에는 닫히지 않습니다. 줄어드는 음에서 여전히 떨림이 들리면 Hold를 올리세요.</p>

  <h2>4. Attack과 Release: 문이 움직이는 속도</h2>
  <p><b>Attack</b>은 짧을수록 좋습니다. 기본값 0.3&nbsp;ms로 조용한 상태에서 피킹하면, 그냥 계산대로라면 첫 0.1&nbsp;ms에 6.2&nbsp;dB 작게 나옵니다. DjentForge의 Modern 3.0 엔진은 소리가 문턱보다 훨씬 크면 문을 더 빨리 열어서, 같은 순간에 0.7&nbsp;dB만 작게 나옵니다. 피킹의 첫 "탁"이 살아남는 이유입니다.</p>
  <p><b>Release</b> 숫자는 "문이 다 닫히는 시간"이 아닙니다. 피크 −20&nbsp;dBFS짜리 음을 딱 멈췄을 때 실제로 소리가 줄어든 시간을 쟀습니다(Hold 12&nbsp;ms 포함).</p>
  @@GHREL@@
  <p>기본값 45&nbsp;ms라도 완전히 조용해지는 데는 0.3초 넘게 걸립니다. 처음 20&nbsp;dB가 빠르게 줄어서 귀에는 "툭" 끊기는 것처럼 들리고, 남은 꼬리는 자연스럽게 사라집니다. 젠트처럼 딱 끊는 리프는 짧게, 음을 울리는 리드는 길게 두는 이유가 이것입니다.</p>

  <h2>5. 키 필터: 게이트의 귀에 거는 필터</h2>
  <p>게이트가 "듣는" 소리와 우리가 "듣는" 소리는 달라도 됩니다. 키 필터(Key HPF)는 게이트가 판단할 때만 쓰는 하이패스 필터로, 실제 소리는 건드리지 않습니다.</p>
  <p>예를 들어 책상 진동이나 전원 험 같은 50&nbsp;Hz 저음 울림이 −50&nbsp;dBFS로 들어온다고 해 봅시다. Threshold −58&nbsp;dB보다 크니 필터가 없으면 게이트가 계속 열려 있습니다. 실제로 키 필터를 20&nbsp;Hz로 두면 게이트가 다 열렸고, 기본값 90&nbsp;Hz와 150&nbsp;Hz에서는 닫힌 채로 있었습니다.</p>
  <p>반대로 너무 높이면 8현·9현의 낮은 음을 게이트가 잘 못 들어서, 길게 누르는 처그 중간에 닫힐 수 있습니다. 그래서 Thall 8-String 프리셋은 70&nbsp;Hz로 낮춰 두었습니다.</p>

  <h2>6. 앰프 앞에 둘까, 뒤에 둘까</h2>
  <p>1장의 표를 다시 보면 답이 나옵니다. 앰프 앞의 DI에서는 연주와 잡음이 66&nbsp;dB 떨어져 있어서 문턱을 어디에 둘지 여유가 많습니다. 앰프 뒤에서는 34~50&nbsp;dB밖에 안 되니, 줄어드는 음의 꼬리와 잡음을 구분하기가 훨씬 어렵습니다.</p>
  <p>문제는 게이트를 앞에만 두면 앰프와 캐비닛이 자체로 내는 잡음은 남는다는 점입니다. 그래서 DjentForge는 <b>판단은 앞의 DI로 하고, 같은 열림·닫힘을 앰프 앞과 뒤에 모두 겁니다</b>(Post Amp 켬, 기본값). 앰프 뒤의 게이트는 앰프 처리 시간만큼 늦춰서 걸기 때문에 피킹과 어긋나지 않습니다. 하드웨어로 치면 게이트의 키 입력에 DI를 꽂아 두는 방식입니다.</p>

  <h2>7. 게이트가 소리를 망치는 경우</h2>
  <ul>
    <li><b>Threshold가 너무 높음</b>: 음의 끝이 잘리고, 약하게 친 고스트 노트가 사라집니다. 연주가 딱딱하고 부자연스럽게 들리면 몇 dB 내리세요.</li>
    <li><b>Release가 너무 짧음</b>: 줄어드는 음이 "뚝" 끊겨서 녹음을 잘라 붙인 것처럼 들립니다. 리드와 코드는 100&nbsp;ms 이상이 무난합니다.</li>
    <li><b>Range가 너무 깊음</b>: 연주 사이가 완전히 죽어서 어색하면 −30&nbsp;dB 정도로 얕게 두세요. 잡음이 조금 남는 대신 자연스럽습니다.</li>
    <li><b>컴프레서를 게이트 앞에</b>: 컴프레서는 작은 소리를 올리기 때문에 잡음과 연주의 차이를 줄입니다. DjentForge는 게이트가 맨 앞, <a href="../compressor-settings/">컴프레서</a>는 캐비닛 뒤에 있습니다.</li>
  </ul>
  <p>실제로 노브를 맞추는 순서와 프리셋별 값은 <a href="../djent-noise-gate/">젠트 노이즈 게이트 세팅</a>에 정리했습니다. 게이트 다음 단계인 앰프와 캐비닛은 <a href="../djent-tone-guide/">젠트 톤 가이드</a>를 보세요.</p>
''')

P[('gatehow', 'en')] = dict(
    title='How a Noise Gate Works: Threshold, Hysteresis, Release | DjentForge',
    desc='How a guitar noise gate cuts the hiss, in plain words: why gain makes noise louder, and what threshold, hysteresis, hold, release and the key filter do, with numbers measured on a real DI.',
    h1='How a noise gate works',
    about=['how a noise gate works', 'noise gate', 'guitar noise', 'hysteresis', 'amp sim plugin'],
    tldr=['A noise gate is <b>a door that shuts when the sound gets quiet</b>. It stays open while you play, and when the level falls under the threshold it closes and cuts the noise in the gaps.',
          'Why gain makes noise louder: an amp turns quiet sounds up far more than loud ones. On a real guitar DI, playing and silence were 66&nbsp;dB apart. After a high-gain preset, only 34 to 50&nbsp;dB.',
          'So a gate decides best by <b>listening to the clean DI before the amp</b>, where the gap is widest. DjentForge listens to the DI and applies the same opening and closing before and after the amp.',
          'Without <b>hysteresis</b> (a close point lower than the open point), a gate flutters on a decaying note. With the hysteresis taken out of the same code, it switched 23 times on one note.'],
    body='''
  <h2>1. Why noise gets louder with gain</h2>
  <p>A guitar cable carries a little noise even when you aren't playing: hum the pickups pick up from nearby electrics, a faint hiss from the audio interface. On a clean tone you barely hear it. Turn the gain up and it suddenly becomes a loud hiss.</p>
  <p>The reason is what distortion does. A high-gain amp turns the signal way up and then squashes the top. Loud sounds already hit the ceiling and can't get louder. Quiet sounds don't reach it, so they come up by the full amount. <b>The gap between loud and quiet shrinks</b>, and the noise climbs toward the level of your playing.</p>
  <p>These were measured with a real humbucker DI (32&nbsp;s) through DjentForge. "Silence" is the first two seconds of the take, hands off the strings.</p>
  @@GHGAP@@
  <p>Through the amp, the playing came up about 10&nbsp;dB, but the noise came up 26 to 43&nbsp;dB. The more gain, as in the 8-string Thall 8-String preset, the smaller the gap. This DI was recorded somewhere quiet, so its noise is low. With a hand resting on the strings or a single-coil pickup, the noise is higher.</p>

  <h2>2. A gate is a door that shuts when it gets quiet</h2>
  <p>A noise gate keeps listening to the level and does this:</p>
  <ol>
    <li><b>Listen</b>: it tracks the level (the envelope). In DjentForge the envelope follows a rise in 0.05&nbsp;ms and a fall over about 8&nbsp;ms, so it catches the pick at once but doesn't shut every time the waveform crosses zero.</li>
    <li><b>Open</b>: when the level goes over the <b>threshold</b>, it opens. How fast is the <b>attack</b>.</li>
    <li><b>Wait</b>: when the level drops, it stays open for the <b>hold</b> time.</li>
    <li><b>Close</b>: then it turns the sound down over the <b>release</b> time. How far down is the <b>range</b>. −90&nbsp;dB is effectively silence.</li>
  </ol>
  <p>One thing a gate can't do: <b>it can't remove noise that's mixed in while you play.</b> When the door is open, guitar and noise both go through. A gate only makes the gaps quiet. If hum bothers you during playing, check cables, grounding and pickups first.</p>

  <h2>3. Hysteresis: why the open and close points differ</h2>
  <p>When a note slowly fades through the threshold, its level wobbles a little above and below it. With a single threshold, the gate opens and closes on every wobble and you hear a rattling, chopped sound. That's called chatter.</p>
  <p>So most gates close at a slightly lower level than they open. DjentForge opens at the threshold and only closes <b>4&nbsp;dB below it</b>. We tested a fading 110&nbsp;Hz note with noise at a −58&nbsp;dB threshold: a version with those 4&nbsp;dB set to 0 switched 23 times, the real code closed once.</p>
  <p>Hold helps the same way. It waits a moment before closing, so brief dips don't shut the door. If you still hear flutter on fading notes, raise the hold.</p>

  <h2>4. Attack and release: how fast the door moves</h2>
  <p><b>Attack</b> works best short. With the default 0.3&nbsp;ms and a pick from silence, the plain math gives the first 0.1&nbsp;ms 6.2&nbsp;dB too quiet. DjentForge's Modern 3.0 engine opens faster when the sound is well above the threshold, so the same moment is only 0.7&nbsp;dB down. That's why the first click of the pick survives.</p>
  <p>The <b>release</b> number isn't "time until fully shut". We measured how long the sound actually took to drop after a note peaking at −20&nbsp;dBFS stopped dead (hold 12&nbsp;ms included).</p>
  @@GHREL@@
  <p>Even at the default 45&nbsp;ms, full silence takes over 0.3&nbsp;s. The first 20&nbsp;dB drops fast, so it sounds like a clean stop, and the rest of the tail fades naturally. That's why stop-start riffs use short releases and ringing leads use long ones.</p>

  <h2>5. Key filter: a filter on the gate's ears</h2>
  <p>What the gate hears doesn't have to be what you hear. The key filter (Key HPF) is a high-pass used only for the gate's decision. It doesn't touch the sound.</p>
  <p>Say a 50&nbsp;Hz rumble, from desk vibration or mains hum, comes in at −50&nbsp;dBFS. That's above a −58&nbsp;dB threshold, so without a filter the gate stays open. With the key filter at 20&nbsp;Hz the gate did open fully. At the default 90&nbsp;Hz, and at 150&nbsp;Hz, it stayed shut.</p>
  <p>Set it too high and the gate can't hear the low notes of an 8- or 9-string well, and may close in the middle of a long low chug. That's why the Thall 8-String preset lowers it to 70&nbsp;Hz.</p>

  <h2>6. Before the amp or after it?</h2>
  <p>The table in section 1 answers it. On the DI before the amp, playing and noise are 66&nbsp;dB apart, so there's plenty of room for the threshold. After the amp it's 34 to 50&nbsp;dB, and a fading note tail is much harder to tell from noise.</p>
  <p>But a gate only before the amp leaves the noise the amp and cabinet make on their own. So DjentForge <b>decides from the DI and applies the same opening and closing both before and after the amp</b> (Post Amp on, the default). The post-amp gate is delayed by the amp's processing time, so it stays in step with the pick. In hardware terms, it's a gate with the DI plugged into its key input.</p>

  <h2>7. When a gate hurts the sound</h2>
  <ul>
    <li><b>Threshold too high</b>: note ends get cut and soft ghost notes disappear. If the playing sounds stiff, lower it a few dB.</li>
    <li><b>Release too short</b>: fading notes stop dead, like a badly edited take. 100&nbsp;ms or more is safe for leads and chords.</li>
    <li><b>Range too deep</b>: if the gaps sound unnaturally dead, try about −30&nbsp;dB. A little noise stays, but it sounds natural.</li>
    <li><b>Compressor before the gate</b>: a compressor lifts quiet sounds, which shrinks the gap between noise and playing. In DjentForge the gate is first, and the <a href="../guitar-compressor-settings/">compressor</a> comes after the cabinet.</li>
  </ul>
  <p>The order for setting the knobs and the values of each preset are in <a href="../djent-noise-gate-settings/">djent noise gate settings</a>. For the rest of the chain, see the <a href="../tight-djent-rhythm-tone/">tight djent rhythm tone checklist</a>.</p>
''')

P[('gatehow', 'ja')] = dict(
    title='ノイズゲートの仕組み：ギターのノイズが増える理由とゲートの開閉をやさしく解説 | DjentForge',
    desc='ノイズゲートがどうやってノイズを止めるのかをやさしく解説。ゲインを上げるとノイズが増える理由と、スレッショルド・ヒステリシス・ホールド・リリース・キーフィルターの仕組みを実際のギターDIで測った数値とともに説明します。',
    h1='ノイズゲートの仕組み',
    about=['ノイズゲート 仕組み', 'ノイズゲート', 'ギター ノイズ', 'ヒステリシス', 'アンプシミュレーター'],
    tldr=['ノイズゲートは<b>音が小さくなると閉まる自動ドア</b>です。弾いている間は開いていて、手を止めて音がスレッショルドより下がると閉まり、その間のノイズを止めます。',
          'ゲインを上げるとノイズが増える理由：アンプは大きな音より小さな音をずっと大きく持ち上げます。実際のギターDIでは演奏と無音の差が66&nbsp;dBでしたが、ハイゲインのプリセットを通すと34〜50&nbsp;dBに縮みました。',
          'だからゲートは、差が大きい<b>アンプの前のクリーンなDIを聞いて</b>判断するのが有利です。DjentForgeはDIで判断し、同じ開閉をアンプの前と後ろにかけます。',
          '開くところと閉じるところをずらす<b>ヒステリシス</b>がないと、減衰する音でゲートがパタパタ開閉します。同じコードでヒステリシスだけ外すと、1音で23回開閉しました。'],
    body='''
  <h2>1. ゲインを上げるとノイズが増えるのはなぜ</h2>
  <p>ギターのケーブルには、弾いていないときも小さなノイズが流れています。ピックアップが周りの電気を拾うハム、オーディオインターフェイスのかすかなヒスなどです。クリーンではほとんど聞こえないのに、ゲインを上げると急に「サー」と大きくなります。</p>
  <p>理由は歪みの仕組みにあります。ハイゲインアンプは信号を大きく持ち上げてから、上を潰して歪ませます。大きな音はもう天井に届いているのでそれ以上大きくなれませんが、小さな音は天井に届かないので持ち上げた分だけ大きくなります。結果として<b>大きな音と小さな音の差が縮み</b>、ノイズが演奏の音に近づきます。</p>
  <p>実際のハムバッカーのギターDI（32秒）をDjentForgeに通して測った値です。「止めている間」は録音の最初の2秒、手を離していた部分です。</p>
  @@GHGAP@@
  <p>アンプを通ると演奏の音は約10&nbsp;dB大きくなりましたが、ノイズは26〜43&nbsp;dBも大きくなりました。8弦用のThall 8-Stringのようにゲインが多いプリセットほど差は小さくなります。このDIは静かな場所で録ったのでノイズはかなり小さいほうで、弦に手を置いていたりシングルコイルだったりすると、ノイズはもっと大きくなります。</p>

  <h2>2. ゲートは「静かになると閉まるドア」</h2>
  <p>ノイズゲートはずっと音の大きさを聞いていて、次のように動きます。</p>
  <ol>
    <li><b>聞く</b>：入ってくる音の大きさ（エンベロープ）を測り続けます。DjentForgeでは上がるときは0.05&nbsp;msで追いつき、下がるときは約8&nbsp;msかけて追います。ピッキングはすぐにつかまえ、波形が0を通るたびに閉じないようにするためです。</li>
    <li><b>開く</b>：大きさが<b>スレッショルド</b>を超えると開きます。開く速さが<b>アタック</b>です。</li>
    <li><b>待つ</b>：音が小さくなっても<b>ホールド</b>の時間だけは開けておきます。</li>
    <li><b>閉じる</b>：そのあと<b>リリース</b>の時間をかけて音を下げます。どこまで下げるかが<b>レンジ</b>です。−90&nbsp;dBならほぼ無音です。</li>
  </ol>
  <p>大事なことがひとつあります。ゲートは<b>弾いている間に混ざっているノイズは消せません。</b>ドアが開いていれば、ギターとノイズは一緒に通ります。ゲートの役目は「止めている間」を静かにすることだけです。弾いている間のハムが気になるなら、まずケーブル、アース、ピックアップを確認してください。</p>

  <h2>3. ヒステリシス：開くところと閉じるところが違う理由</h2>
  <p>音がゆっくり減衰してスレッショルドのあたりを通ると、音の大きさがその上下を少しずつ揺れます。しきい値がひとつだけだと、そのたびにゲートが開いたり閉じたりして「ジジジ」と途切れる音になります。これをチャタリングといいます。</p>
  <p>そこで多くのゲートは、閉じるところを開くところより少し低くしています。DjentForgeはスレッショルドで開き、<b>そこから4&nbsp;dB下がって</b>はじめて閉じます。ノイズの混ざった減衰する110&nbsp;Hzの音をスレッショルド−58&nbsp;dBで試すと、この4&nbsp;dBを0にした版は23回開閉し、元のコードは1回閉じただけでした。</p>
  <p>ホールドも同じ役目を手伝います。閉じる前に少し待つので、一瞬の揺れでは閉じません。減衰する音でまだパタパタ聞こえるなら、ホールドを上げてください。</p>

  <h2>4. アタックとリリース：ドアが動く速さ</h2>
  <p><b>アタック</b>は短いほうが良いです。初期値0.3&nbsp;msで無音からピッキングすると、計算どおりなら最初の0.1&nbsp;msは6.2&nbsp;dB小さく出ます。DjentForgeのModern 3.0エンジンは、音がしきい値よりずっと大きいときはドアを速く開けるので、同じ瞬間でも0.7&nbsp;dBしか下がりません。ピッキングの最初の「カッ」が残るのはこのためです。</p>
  <p><b>リリース</b>の数字は「完全に閉じるまでの時間」ではありません。ピーク−20&nbsp;dBFSの音をピタッと止めたとき、実際に音が下がるまでの時間を測りました（ホールド12&nbsp;msを含む）。</p>
  @@GHREL@@
  <p>初期値の45&nbsp;msでも、完全に静かになるまで0.3秒以上かかります。最初の20&nbsp;dBが速く下がるので耳には「スパッ」と止まったように聞こえ、残りの余韻は自然に消えます。ジェントのように止めるリフは短く、音を伸ばすリードは長くする理由がこれです。</p>

  <h2>5. キーフィルター：ゲートの耳にかけるフィルター</h2>
  <p>ゲートが「聞く」音と、私たちが「聞く」音は違っていてかまいません。キーフィルター（Key HPF）はゲートが判断するときだけに使うハイパスフィルターで、実際の音には触れません。</p>
  <p>たとえば机の振動や電源のハムのような50&nbsp;Hzの低い響きが−50&nbsp;dBFSで入ってきたとします。スレッショルド−58&nbsp;dBより大きいので、フィルターがなければゲートは開きっぱなしです。実際にキーフィルターを20&nbsp;Hzにするとゲートは全開になり、初期値の90&nbsp;Hzと150&nbsp;Hzでは閉じたままでした。</p>
  <p>逆に上げすぎると、8弦・9弦の低い音をゲートがうまく聞けず、長く伸ばす低い刻みの途中で閉じることがあります。だからThall 8-Stringプリセットは70&nbsp;Hzまで下げてあります。</p>

  <h2>6. アンプの前に置くか、後ろに置くか</h2>
  <p>1章の表を見ると答えが出ます。アンプの前のDIでは演奏とノイズが66&nbsp;dB離れているので、しきい値をどこに置くか余裕があります。アンプの後ろでは34〜50&nbsp;dBしかないので、減衰する音の余韻とノイズを見分けるのがずっと難しくなります。</p>
  <p>ただし前だけにゲートを置くと、アンプやキャビネットが自分で出すノイズは残ります。そこでDjentForgeは<b>判断は前のDIで行い、同じ開閉をアンプの前と後ろの両方にかけます</b>（Post Ampオン、初期値）。後ろのゲートはアンプの処理時間の分だけ遅らせてかけるので、ピッキングとずれません。ハードウェアでいえば、ゲートのキー入力にDIを挿しておくやり方です。</p>

  <h2>7. ゲートが音を悪くするとき</h2>
  <ul>
    <li><b>スレッショルドが高すぎる</b>：音の終わりが切れ、弱く弾いたゴーストノートが消えます。演奏が硬く不自然に聞こえたら数dB下げてください。</li>
    <li><b>リリースが短すぎる</b>：減衰する音が「ブツッ」と切れて、録音を切り貼りしたように聞こえます。リードやコードは100&nbsp;ms以上が無難です。</li>
    <li><b>レンジが深すぎる</b>：演奏の間が完全に死んで不自然なら、−30&nbsp;dBくらいに浅くしてください。ノイズが少し残るかわりに自然になります。</li>
    <li><b>コンプをゲートの前に</b>：コンプは小さな音を持ち上げるので、ノイズと演奏の差を縮めます。DjentForgeではゲートがいちばん前、<a href="../compressor-settings/">コンプ</a>はキャビネットの後ろにあります。</li>
  </ul>
  <p>実際につまみを合わせる順番とプリセットごとの値は<a href="../djent-noise-gate/">ジェントのノイズゲート設定</a>にまとめました。ゲートの次のアンプとキャビネットは<a href="../djent-tone-guide/">ジェントの音作りガイド</a>を見てください。</p>
''')


TOPIC_ORDER = ['mac', 'ers', 'gate', 'gatehow', 'od', 'comp']


def rel(frm, to):
    """relative link from page path frm (a folder) to site path to"""
    depth = frm.count('/')
    return '../' * depth + to


def page(topic, lang):
    d = P[(topic, lang)]
    ui = UI[lang]
    path = PATHS[topic][lang]
    up = '../' * path.count('/')
    home = up + ui['home']
    body = d['body']
    th = TABLE_HEADS[lang]
    body = body.replace('@@THALL@@', thall_table(th['thall']))
    g1, g2 = gate_tables(th['gate1'], th['gate2'])
    body = body.replace('@@GATE1@@', g1).replace('@@GATE2@@', g2)
    body = body.replace('@@ODKNOBS@@', tbl(*OD_KNOBS[lang])).replace('@@ODUSES@@', tbl(*OD_USES[lang]))
    for k, tb in (('COMPKNOBS', COMP_KNOBS), ('COMPATTACK', COMP_ATTACK), ('COMPTHR', COMP_THR), ('COMPUSES', COMP_USES), ('GHGAP', GH_GAP), ('GHREL', GH_REL)):
        body = body.replace('@@%s@@' % k, tbl(*tb[lang]))
    date, date_txt = (TOPIC_DATE[topic][0], TOPIC_DATE[topic][1][lang]) if topic in TOPIC_DATE else (DATE, ui['date'])
    alts = ''.join('<link rel="alternate" hreflang="%s" href="%s%s">\n' % (l, U, PATHS[topic][l]) for l in ('en', 'ko', 'ja'))
    alts += '<link rel="alternate" hreflang="x-default" href="%s%s">\n' % (U, PATHS[topic]['en'])
    ld = {"@context": "https://schema.org", "@type": "TechArticle", "inLanguage": lang, "headline": d['h1'],
          "description": d['desc'], "datePublished": date, "dateModified": date,
          "image": U + "assets/img/og.jpg",
          "author": {"@type": "Organization", "name": "DjentForge", "url": U},
          "publisher": {"@type": "Organization", "name": "DjentForge"},
          "mainEntityOfPage": U + path, "about": d['about']}
    other = {'en': 'English', 'ko': '한국어', 'ja': '日本語'}
    langlinks = ' · '.join('<a href="%s%s" hreflang="%s">%s</a>' % (up, PATHS[topic][l], l, other[l]) for l in ('en', 'ko', 'ja') if l != lang)
    nav = ''.join('      <a href="%s%s">%s</a>\n' % (home, h, t) for h, t in ui['nav'])
    nav += '      <a href="%s%s">%s</a>\n' % (up, ui['notes'][0], ui['notes'][1])
    tldr = ''.join('      <li>%s</li>\n' % x for x in d['tldr'])
    related = ''.join('    <li><a href="%s%s">%s</a></li>\n' % (up, PATHS[t][lang], P[(t, lang)]['h1']) for t in TOPIC_ORDER if t != topic)
    foot_links = ('<a href="%s">English</a> · <a href="%sko/">한국어</a> · <a href="%sja/">日本語</a> · '
                  '<a href="https://www.youtube.com/channel/UCWJcssxDD01keRQFa7kHtsQ" rel="noopener">YouTube</a> · '
                  '<a href="https://www.instagram.com/forgestudio12/" rel="noopener">Instagram</a>') % (up, up, up)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{d['title']}</title>
<meta name="description" content="{d['desc']}">
<meta name="theme-color" content="#050506">
<meta property="og:type" content="article">
<meta property="og:title" content="{d['h1']}">
<meta property="og:description" content="{d['desc']}">
<meta property="og:image" content="{U}assets/img/og.jpg">
<meta property="og:url" content="{U}{path}">
<link rel="canonical" href="{U}{path}">
{alts}<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
<link rel="icon" href="{up}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}styles.css?v={CSS_V}">
</head>
<body>

<header class="nav scrolled">
  <div class="nav-in">
    <a class="logo" href="{home}" aria-label="DjentForge">{LOGO}<span>DJENTFORGE</span></a>
    <nav class="links" aria-label="Main">
{nav}    </nav>
    <div class="nav-r">
      <a class="btn btn-sm btn-w" href="{home}#download">{ui['dl']}</a>
    </div>
  </div>
</header>

<main class="art">
  <p class="crumb"><a href="{home}">DjentForge</a> / {ui['crumb']}</p>
  <h1>{d['h1']}</h1>
  <p class="meta">{date_txt} · {langlinks}</p>

  <div class="tldr">
    <p><b>{ui['tldr']}</b></p>
    <ul>
{tldr}    </ul>
  </div>
{body}
  <h2>{ui['related']}</h2>
  <ul>
{related}  </ul>

  <div class="cta">
    <p>{ui['cta']}</p>
    <a class="btn btn-w" href="{home}#download">{ui['cta_dl']}</a>
    <a class="btn btn-o" href="{FORM}" target="_blank" rel="noopener" data-goatcounter-click="form-guide-{topic}-{lang}">{ui['cta_form']}</a>
  </div>
</main>

<footer class="foot">
  <div class="wrap foot-in">
    <a class="logo" href="{home}">{LOGO}<span>DJENTFORGE</span></a>
    <p>{ui['foot']}</p>
    <p class="small">{foot_links}</p>
    <p class="small">© 2026 DjentForge. VST is a trademark of Steinberg Media Technologies GmbH. Mac, macOS, Logic Pro and GarageBand are trademarks of Apple Inc.</p>
  </div>
</footer>
<script data-goatcounter="https://djentforge.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''


for topic in TOPIC_ORDER:
    for lang in ('en', 'ko', 'ja'):
        out = os.path.join(root, PATHS[topic][lang], 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(page(topic, lang))
        print('wrote', PATHS[topic][lang])
