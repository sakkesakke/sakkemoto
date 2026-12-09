#!/usr/bin/env python3
"""Original vector artwork, with no external image or font requests."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
ASSETS.mkdir(exist_ok=True)


def save(name, body, background, width=640, height=400):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}"><rect width="{width}" height="{height}" fill="{background}"/>{body}</svg>'
    (ASSETS / (name + '.svg')).write_text(svg)


save('chapter', '''
<defs><pattern id="grid" width="42" height="42" patternUnits="userSpaceOnUse"><path d="M42 0H0V42" fill="none" stroke="#d2ddc9" stroke-width=".7"/></pattern></defs>
<rect width="680" height="680" fill="url(#grid)"/>
<circle cx="510" cy="148" r="70" fill="#e4a475"/>
<path d="M48 574h585" stroke="#456249" stroke-width="2"/>
<path d="M90 573V442h114V344h115v-96h116v325" fill="#6c8662"/>
<path d="M90 442h114v-98h115v-96h116" fill="none" stroke="#183e32" stroke-width="2"/>
<path d="M203 442v131m115-229v229m116-325v325" stroke="#9bb28b" stroke-width="1.5"/>
<g transform="rotate(-9 340 400)"><rect x="230" y="215" width="275" height="342" rx="6" fill="#143f33"/>
<rect x="243" y="202" width="275" height="342" rx="6" fill="#fdfdf5" stroke="#183e32" stroke-width="1.5"/>
<path d="M274 202v342" stroke="#c5d3bb"/>
<path d="M291 330h189m-189 24h166m-166 24h187m-187 64h187m-187 24h154m-154 24h174" stroke="#d2dcc9" stroke-width="1.5"/>
<text x="294" y="256" font-family="Arial,sans-serif" font-size="10" letter-spacing="2" fill="#406042">A LITTLE MORE CLARITY</text>
<text x="292" y="293" font-family="Georgia,serif" font-size="27" fill="#183e32">Your next chapter.</text>
<circle cx="458" cy="407" r="19" fill="#e4a475"/><path d="m450 407 6 6 12-13" fill="none" stroke="#183e32" stroke-width="2"/>
</g>
<path d="M540 573v-96m0 44c-47-6-66-27-65-60 42 0 64 20 65 60m0-20c4-50 26-77 60-79 4 41-15 72-60 79" fill="#315b3d" stroke="#183e32" stroke-width="1.5"/>
<path d="M505 572h69l10-56h-89z" fill="#cb784d" stroke="#183e32" stroke-width="1.5"/>
<path d="M81 178l10-28 10 28 28 10-28 10-10 28-10-28-28-10z" fill="#315b3d"/>
<g transform="rotate(13 156 552)"><rect x="93" y="537" width="130" height="17" rx="4" fill="#c87d52" stroke="#183e32"/><path d="m223 537 25 8-25 9" fill="#fff8df" stroke="#183e32"/></g>
<text x="68" y="634" font-family="Arial,sans-serif" font-size="11" letter-spacing="2.5" fill="#315b3d">SMALL STEPS. CONSIDERED CHOICES.</text>
''', '#e4eddc', 680, 680)

save('build', '''<circle cx="465" cy="110" r="50" fill="#e8b18c"/><path d="M100 330h440" stroke="#294635" stroke-width="2"/><path d="M180 328V160l140-72 140 72v168" fill="#8fa481" stroke="#294635" stroke-width="2"/><path d="m154 167 166-87 166 87" fill="none" stroke="#294635" stroke-width="5"/><rect x="272" y="226" width="95" height="102" fill="#f4f3e6" stroke="#294635" stroke-width="2"/><rect x="211" y="181" width="49" height="49" fill="#e8b18c" stroke="#294635" stroke-width="2"/><path d="M236 181v49m-25-25h49" stroke="#294635"/><circle cx="350" cy="278" r="3" fill="#294635"/><path d="M425 328v-56c-22-4-35-15-35-36 24 0 36 13 35 36 0-36 15-55 40-56 1 29-12 48-40 56" fill="#335b3f"/><rect x="401" y="296" width="49" height="32" rx="3" fill="#c8835a" stroke="#294635"/>''', '#e7ecdf')
save('grow', '''<circle cx="143" cy="119" r="48" fill="#f1c89f"/><path d="M112 329h416" stroke="#294635" stroke-width="2"/><path d="M319 282V108m0 93c-79-8-111-39-109-86 64 0 106 28 109 86m0 38c8-72 45-107 103-104 0 58-39 94-103 104" fill="#668965" stroke="#294635" stroke-width="2"/><path d="M258 273h123l-20 54h-84z" fill="#e0a178" stroke="#294635" stroke-width="2"/><ellipse cx="464" cy="312" rx="37" ry="13" fill="#c4cfae" stroke="#294635"/><path d="M427 303v10m74-10v10" stroke="#294635"/><ellipse cx="464" cy="302" rx="37" ry="13" fill="#edf0d9" stroke="#294635"/>''', '#eef0e2')
save('time', '''<path d="M100 329h440" stroke="#454b3e" stroke-width="2"/><circle cx="320" cy="206" r="123" fill="#f7f6eb" stroke="#454b3e" stroke-width="2"/><circle cx="320" cy="206" r="108" fill="#e0e6d6" stroke="#454b3e"/><path d="M320 116v15m90 75h-15m-75 90v-15m-90-75h15m75-67v67l50 29" stroke="#454b3e" stroke-width="4" stroke-linecap="round"/><circle cx="320" cy="206" r="7" fill="#454b3e"/><path d="m237 95-28-27m194 27 28-27" stroke="#454b3e" stroke-width="7"/><path d="M189 92c4-23 23-34 42-26m178 0c19-8 38 3 42 26" fill="#cb8f68" stroke="#454b3e" stroke-width="2"/><circle cx="145" cy="260" r="36" fill="#cb8f68"/><path d="m140 260 5 5 12-15" stroke="#454b3e" stroke-width="2" fill="none"/>''', '#e8e8dc')
save('plan', '''<circle cx="480" cy="109" r="48" fill="#cedbbf"/><g transform="rotate(-8 320 205)"><rect x="200" y="73" width="240" height="258" rx="5" fill="#6f8a68" stroke="#294635" stroke-width="2"/><rect x="214" y="62" width="240" height="258" rx="5" fill="#faf9f0" stroke="#294635" stroke-width="2"/><path d="M245 62v258m25-196h150m-150 43h150m-150 43h150m-150 43h150" stroke="#b6c5ab" stroke-width="2"/><rect x="273" y="99" width="20" height="18" rx="2" fill="#d89b73"/><rect x="273" y="142" width="20" height="18" rx="2" fill="#d89b73"/><rect x="273" y="185" width="20" height="18" rx="2" fill="#d89b73"/><path d="m278 108 5 5 10-12m-15 50 5 5 10-12" stroke="#294635" stroke-width="1.5" fill="none"/></g><path d="M111 338h421" stroke="#294635" stroke-width="2"/>''', '#e4eddf')
save('compare', '''<path d="M98 326h445" stroke="#294635" stroke-width="2"/><rect x="139" y="103" width="170" height="216" rx="5" fill="#f9f7ed" stroke="#294635" stroke-width="2"/><rect x="331" y="84" width="170" height="235" rx="5" fill="#d6e2c8" stroke="#294635" stroke-width="2"/><rect x="160" y="127" width="128" height="55" fill="#e3b38d"/><rect x="352" y="107" width="128" height="55" fill="#71916d"/><path d="M161 213h123m-123 23h90m-90 23h114m68-68h122m-122 23h101m-101 23h114m-114 23h80" stroke="#72866c" stroke-width="2"/><circle cx="416" cy="295" r="18" fill="#315b3d"/><path d="m408 295 6 6 12-13" stroke="#fff" stroke-width="2" fill="none"/>''', '#eeebe0')
save('steps', '''<circle cx="452" cy="111" r="50" fill="#d89c73"/><path d="M100 326h440" stroke="#294635" stroke-width="2"/><path d="M156 326v-70h100v-70h100v-70h100v210" fill="#819a75" stroke="#294635" stroke-width="2"/><path d="M256 256v70m100-140v140" stroke="#b5c4a7" stroke-width="2"/><path d="M182 155h51m-25-25v51" stroke="#294635" stroke-width="3"/><path d="m486 265 9-23 9 23 23 9-23 9-9 23-9-23-23-9z" fill="#315b3d"/>''', '#e5ecdf')
save('favicon', '<path fill="#2d6348" d="M38 6H21a11 11 0 0 0 0 22h6a3 3 0 0 1 0 6H10l4 8h13a11 11 0 0 0 0-22h-6a3 3 0 0 1 0-6h13z"/>', '#f8faf6', 48, 48)
save('social', '<text x="65" y="90" font-family="Arial,sans-serif" font-weight="bold" font-size="36" fill="#235e48">sakkemoto.</text><text x="65" y="220" font-family="Georgia,serif" font-size="62" fill="#18342d">Make room for</text><text x="65" y="292" font-family="Georgia,serif" font-style="italic" font-size="62" fill="#235e48">what comes next.</text>', '#e4eddc', 900, 450)

print('Created 9 original SVG assets')

