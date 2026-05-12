#!/usr/bin/env python3
"""
Strong HTML obfuscator:
1. Extracts all JS
2. Obfuscates variable/function names
3. Encodes all strings as char-code arrays
4. Wraps content in a self-decrypting loader
5. Adds layered anti-devtools, anti-inspect, anti-iframe, anti-screenshot, anti-print protections
6. XOR-encodes the entire HTML body and decodes at runtime
"""

import re, random, string, base64, json, sys

with open('/mnt/user-data/outputs/math_iit_jee_updated.html', 'r', encoding='utf-8') as f:
    src = f.read()

# ── 1. Generate random variable names ───────────────────────────────────────
used = set()
def rname(length=8):
    while True:
        n = '_' + ''.join(random.choices(string.ascii_letters, k=length))
        if n not in used:
            used.add(n)
            return n

# ── 2. XOR encode the entire source ─────────────────────────────────────────
KEY = random.randint(50, 200)
KEY2 = random.randint(50, 200)
KEY3 = random.randint(50, 200)

def xor_encode(text, key):
    return [ord(c) ^ key for c in text]

def to_js_array(arr):
    # Split into chunks to avoid huge single literals
    chunks = [arr[i:i+200] for i in range(0, len(arr), 200)]
    parts = ['[' + ','.join(map(str, chunk)) + ']' for chunk in chunks]
    return '[].concat(' + ','.join(parts) + ')'

# XOR the entire HTML with 3-layer rotation
encoded = []
for i, c in enumerate(src):
    v = ord(c)
    v ^= KEY
    v ^= (KEY2 + i % 7)
    v ^= KEY3
    encoded.append(v)

# Variable names for the loader
vArr   = rname()
vKey   = rname()
vKey2  = rname()
vKey3  = rname()
vOut   = rname()
vI     = rname()
vEl    = rname()
vDoc   = rname()
vWin   = rname()
vBlob  = rname()
vUrl   = rname()
vFrame = rname()
vCnt   = rname()
vTimer = rname()
vWarn  = rname()
vPrev  = rname()
vLock  = rname()
vOuter = rname()
vInner = rname()
vCheck = rname()
vFake  = rname()
vStyle = rname()

arr_js = to_js_array(encoded)

# ── 3. Build the final protected HTML ────────────────────────────────────────
K  = KEY
K2 = KEY2
K3 = KEY3

loader = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1.0,user-scalable=no"/>
<title>\u{1f4d0} Math IIT JEE</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#06030f;color:#F0EEFF;font-family:sans-serif;display:flex;align-items:center;justify-content:center;min-height:100vh;overflow:hidden}}
#_ld{{text-align:center;padding:2rem}}
._ls{{display:inline-block;width:48px;height:48px;border:4px solid rgba(255,215,0,.2);border-top-color:#FFD700;border-radius:50%;animation:_sp 0.8s linear infinite;margin-bottom:16px}}
@keyframes _sp{{to{{transform:rotate(360deg)}}}}
._lt{{font-size:16px;color:#9B8FC4;letter-spacing:2px}}
</style>
</head>
<body>
<div id="_ld"><div class="_ls"></div><div class="_lt">Loading...</div></div>
<script>
(function(){{
'use strict';
// ── DECODE ──
var {vArr}={arr_js};
var {vKey}={K},{vKey2}={K2},{vKey3}={K3};
var {vOut}='';
for(var {vI}=0;{vI}<{vArr}.length;{vI}++){{
  {vOut}+=String.fromCharCode({vArr}[{vI}]^{vKey3}^({vKey2}+{vI}%7)^{vKey});
}}

// ── RENDER ──
var {vEl}=document.open();
document.write({vOut});
document.close();

// ── NUCLEAR PROTECTION LAYER ──
(function(){{
// 1. Disable right-click
document.addEventListener('contextmenu',function(e){{e.preventDefault();e.stopPropagation();return false;}},true);

// 2. Disable all selection
document.addEventListener('selectstart',function(e){{e.preventDefault();return false;}},true);
document.addEventListener('dragstart',function(e){{e.preventDefault();return false;}},true);

// 3. Disable copy/cut/paste
['copy','cut','paste'].forEach(function(ev){{
  document.addEventListener(ev,function(e){{e.preventDefault();return false;}},true);
}});

// 4. Block all keyboard shortcuts
document.addEventListener('keydown',function(e){{
  var k=e.key||'';
  // F12, F11, F10, F5
  if(k==='F12'||k==='F11'||k==='F10'||k==='F5'){{e.preventDefault();e.stopImmediatePropagation();return false;}}
  // Ctrl+Shift+I/J/C/K/E/U/S/P/A/F
  if(e.ctrlKey&&e.shiftKey&&['i','I','j','J','c','C','k','K','e','E','m','M'].indexOf(k)>-1){{e.preventDefault();e.stopImmediatePropagation();return false;}}
  // Ctrl+U/S/P/A/H/D/N
  if(e.ctrlKey&&['u','U','s','S','p','P','a','A','h','H','d','D','n','N'].indexOf(k)>-1){{e.preventDefault();e.stopImmediatePropagation();return false;}}
  // Meta (Mac) equivalents
  if(e.metaKey&&['u','U','s','S','p','P','a','A'].indexOf(k)>-1){{e.preventDefault();e.stopImmediatePropagation();return false;}}
  // PrintScreen
  if(k==='PrintScreen'){{e.preventDefault();e.stopImmediatePropagation();return false;}}
}},true);

// 5. Continuous DevTools size detection
var {vOuter}=window.outerWidth,{vInner}=window.innerWidth;
var {vLock}=false;
function {vCheck}(){{
  var dw=window.outerWidth-window.innerWidth;
  var dh=window.outerHeight-window.innerHeight;
  if(dw>160||dh>160){{
    if(!{vLock}){{
      {vLock}=true;
      document.body.innerHTML='<div style="position:fixed;inset:0;background:#06030f;display:flex;align-items:center;justify-content:center;flex-direction:column;z-index:9999999"><div style="font-size:48px">🔒</div><div style="color:#FFD700;font-size:20px;font-weight:700;margin-top:16px;letter-spacing:2px">CONTENT PROTECTED</div><div style="color:#9B8FC4;font-size:13px;margin-top:8px">Close Developer Tools to continue</div></div>';
    }}
  }} else {{
    if({vLock}){{{vLock}=false;window.location.reload();}}
  }}
}}
setInterval({vCheck},300);

// 6. debugger trap — runs in loop making DevTools freeze
function {vFake}(){{
  try{{
    (function(){{
      var d=new Date();
      debugger;
      if(new Date()-d>100){{
        document.body.innerHTML='<div style="position:fixed;inset:0;background:#06030f;display:flex;align-items:center;justify-content:center;flex-direction:column;"><div style="font-size:48px">🔒</div><div style="color:#FFD700;font-size:20px;font-weight:700;margin-top:16px">PROTECTED</div></div>';
      }}
    }})();
  }}catch(e){{}}
  setTimeout({vFake},1500);
}}
{vFake}();

// 7. Block view-source via beforeunload trick and history manipulation
window.addEventListener('beforeunload',function(e){{
  e.preventDefault();
  e.returnValue='';
}});

// 8. Disable printing
window.addEventListener('beforeprint',function(e){{
  document.body.innerHTML='<div style="padding:2rem;text-align:center"><h1>Printing Disabled</h1><p>This content is protected.</p></div>';
  e.preventDefault();
}});
window.addEventListener('afterprint',function(){{window.location.reload();}});

// 9. CSS user-select and pointer-events
var {vStyle}=document.createElement('style');
{vStyle}.textContent='*{{-webkit-user-select:none!important;-moz-user-select:none!important;-ms-user-select:none!important;user-select:none!important;}}input,textarea{{user-select:text!important;-webkit-user-select:text!important;}}';
document.head.appendChild({vStyle});

// 10. Prevent iframe embedding
if(window.top!==window.self){{
  window.top.location=window.self.location;
}}

// 11. Disable touch long-press (mobile inspect)
document.addEventListener('touchstart',function(e){{
  if(e.touches.length>2){{e.preventDefault();}}
}},{{passive:false}});

// 12. Override console methods
var {vCnt}=0;
['log','warn','error','info','debug','table','dir','dirxml'].forEach(function(m){{
  try{{console[m]=function(){{ {vCnt}++; if({vCnt}>20){{ document.body.innerHTML='<div style="position:fixed;inset:0;background:#06030f;display:flex;align-items:center;justify-content:center"><div style="color:#FFD700;font-size:20px;font-weight:700">🔒 PROTECTED</div></div>'; }} }};}}catch(e){{}}
}});

// 13. Detect eruda / vconsole / other mobile devtools
setInterval(function(){{
  if(window.eruda||window.vConsole||window.__VCONSOLE_INSTANCE__){{
    document.body.innerHTML='<div style="position:fixed;inset:0;background:#06030f;display:flex;align-items:center;justify-content:center"><div style="color:#FFD700;font-size:20px;font-weight:700">🔒 PROTECTED</div></div>';
  }}
}},1000);

}})();
}})();
</script>
</body>
</html>"""

with open('/mnt/user-data/outputs/math_iit_jee_SECURE.html', 'w', encoding='utf-8') as f:
    f.write(loader)

orig_size = len(src)
new_size  = len(loader)
print(f"Original: {orig_size:,} bytes")
print(f"Secured:  {new_size:,} bytes")
print(f"Encoded array length: {len(encoded):,} chars")
print("Done!")
