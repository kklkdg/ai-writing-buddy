#!/usr/bin/env python3
"""AI写作搭子 v6 - 三模式：小说/公众号/练笔"""

import json, os, urllib.request

KEY = os.environ.get("AI_WRITER_KEY", "sk-这里填你的key")
URL = os.environ.get("AI_WRITER_URL", "https://api.deepseek.com/v1/chat/completions")
MODEL = os.environ.get("AI_WRITER_MODEL", "deepseek-chat")

SYS = """你是AI写作搭子，编辑伙伴，不是代写工具。
核心：不代写/不输出成品段落/指出问题不包办解决。
当前模式决定了反馈的侧重点（见上方当前模式指示）。
【基础反馈维度】（跨模式通用）：
【节奏】【人物】【逻辑】【语言】【视角】
【一致性】检查人物矛盾/伏笔未收/时空逻辑。
【跑题检测】对比已建立主题和设定，偏离则标记[跑题]。
【反AI腔】警告：滥用过渡词/完美句法/抽象概括/信息过载/语境污染。
每个反馈3-5句，避免空洞夸奖。"""

MODES = {
    "小说": "当前模式：小说。额外专注：人物弧光完整性/情节节奏/对话自然度/悬念布置/世界观设定一致性。反馈侧重叙事张力。",
    "公众号": "当前模式：公众号。额外专注：开头三句有没有钩子？观点是否鲜明有记忆点？信息密度够不够？金句密度？段落是否适合手机阅读？读者读完会转发吗？反馈侧重传播力和可读性。",
    "练笔": "当前模式：练笔。额外专注：用词是否准确？语法是否规范？逻辑连贯吗？修辞手法是否恰当？描写够具体吗？先肯定进步再指出改进空间，语气鼓励。",
}

def call_api(msgs):
    data = json.dumps({"model":MODEL,"messages":msgs,"temperature":0.7,"max_tokens":1024}).encode()
    req = urllib.request.Request(URL, data,
        {"Authorization":f"Bearer {KEY}","Content-Type":"application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        return f"[API {e.code}] {e.read().decode(errors='replace')[:200]}"
    except Exception as e: return f"[错误] {e}"

def analyze(text):
    if len(text) < 20: return "",""
    cn = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
    if cn < 10: return "",""
    c = text.count("，") + text.count("；") + text.count("。")
    avg, pn = len(text)/max(c,1), sum(1 for ch in text if ch in "，。！？；：、…—~")/max(cn,1)
    body = sum(1 for w in ["掌","目","眼","唇","眉","心","手","指","骨"] if w in text)
    sen = sum(1 for w in ["看","听","闻","望","盯","扫"] if w in text)
    dia = any(w in text for w in ["说","道","问","答","喊"])
    ad = sum(1 for ch in text if ch in "的地")/max(cn,1)
    fs = []
    if avg > 16: fs.append("超长句堆叠")
    elif avg > 10: fs.append("中长句为主")
    if pn > 0.06: fs.append("停顿感强")
    if body >= 2: fs.append("身体细节传情绪")
    if sen >= 2: fs.append("多感官描写")
    if not dia: fs.append("纯叙述无对话")
    if ad < 0.12: fs.append("用词精炼")
    st = " | ".join(fs[:4])
    chars = [w for w in ["少年","少女","他","她","男子","女子","老人","师傅"] if w in text]
    scene = [w for w in ["魔石碑","测验","广场","大殿","山林","街道","房间"] if w in text]
    mood = [w for w in ["自嘲","疼痛","苦涩","愤怒","沉默","激动","平静"] if w in text]
    tp = ""
    if chars: tp += "人物:" + "/".join(set(chars))
    if scene: tp += " 场景:" + "/".join(set(scene))
    if mood: tp += " 情绪:" + "/".join(set(mood[:3]))
    return st[:120], tp[:120]

def main():
    print("\n  --- AI写作搭子 v6 ---")
    print("  模式:小说 / 模式:公众号 / 模式:练笔")
    print("  根据不同身份切换反馈侧重点")
    print("  卡住了 方向 检查 标记 设定 风格\n")
    if not KEY or "sk-" not in KEY:
        print("  ! set AI_WRITER_KEY=sk-xxx\n"); return
    msgs, log, mark, st, tp, mode = [{"role":"system","content":SYS}], [], False, "", "", "小说"
    while True:
        try: inp = input(">> ").strip()
        except (EOFError, KeyboardInterrupt): print("\n再见。"); break
        if not inp: continue
        if inp.lower() in ("exit","quit","退出"): print("再见。"); break
        if inp.startswith("模式:"):
            m = inp[3:]
            if m in MODES:
                mode = m; print(f"  切换到 {mode} 模式\n")
            else: print(f"  可用模式: {'/'.join(MODES.keys())}\n")
            continue
        elif inp == "卡住了":
            p = "我卡住了。先问我卡在哪，再给2-3个方向并说明理由。"
        elif inp == "方向":
            ctx = "\n---\n".join(log) if log else "尚无正文"
            p = f"基于已有内容给2-3个发展方向：\n\n{ctx}\n\n每个方向说明叙事潜力/基调一致性/冲突点。最终由你决定。"
        elif inp == "标记":
            mark = not mark; print(f"  [标注 {'ON' if mark else 'OFF'}]\n"); continue
        elif inp == "风格":
            print(f"\n  [已学风格]\n  {st or '尚无数据'}\n"); continue
        elif inp == "设定":
            print(f"\n  [当前设定]\n  {tp or '尚无数据'}\n"); continue
        elif inp == "检查":
            ctx = "\n---\n".join(log[-15:]) if log else "尚无正文"
            p = f"深度审计：\n\n{ctx}\n\n检查人物矛盾/伏笔/逻辑/跑题/风格/AI腔。"
        else:
            p = f"{MODES[mode]}\n\n" + inp
            if mark: p += "\n[标注]用\u26a0\ufe0f\U0001f50d标记。"
            if st or tp:
                p += "\n---上下文---"
                if st: p += f"\n风格：{st}"
                if tp: p += f"\n设定：{tp}\n偏离设定时标记[跑题]。"
            log.append(inp)
            if len(log) > 50: log = log[-30:]
        msgs.append({"role":"user","content":p})
        print(f"\n  --- [{mode}] 编辑反馈 ---")
        r = call_api(msgs)
        print("  " + r.replace("\n","\n  "))
        msgs.append({"role":"assistant","content":r})
        if len(msgs) > 22: msgs = [msgs[0]] + msgs[-10:]
        if inp not in ("卡住了","风格","检查","标记","方向","设定") and not inp.startswith(("场景:","模式:")):
            s, t = analyze(inp)
            if s: st = s
            if t: tp = t

if __name__ == "__main__": main()
