#!/usr/bin/env python3
"""重新套用 Codex 選單的繁體中文說明。用法：python3 zh-TW/apply_zh_descriptions.py ."""
import json
import re
import sys
from pathlib import Path

INTRO = "需要找文獻、做文獻回顧或撰寫論文時使用。幫你規劃與修改論文、依條件篩選文獻、在投稿或口試前模擬審查，也能規劃實驗，從研究一路做到定稿。"
SHORT = "查文獻、寫論文、改論文、模擬審查，可用 ars-plan 等別名"
PROMPT = "使用 $academic-research-suite 的 ars-plan，幫我規劃論文架構並找出缺少的證據。"
JSON_VALUES = {
    "description": "ARS-Codex 是 Academic Research Skills 的 Codex 版本，支援深入研究、學術寫作、論文審查、依計畫篩選文獻、研究流程及實驗規劃。",
    "shortDescription": "研究、寫作、審查與實驗規劃工作流程。",
    "longDescription": "ARS-Codex 是 Academic Research Skills 的 Codex 版本。支援以問答釐清研究問題、文獻與系統性回顧、依計畫由互不知道對方判斷的審查者篩選文獻、依 IMRaD 架構規劃與撰寫論文、論文修改指導、模擬同儕審查、引用與完整性查核、實驗規劃，以及分階段從研究到定稿。",
    "defaultPrompt": ["根據我的研究筆記規劃論文。", "像期刊審查委員一樣審查我的論文。", "整理文獻回顧並找出研究缺口。"],
}


def replace_one(text, pattern, replacement, label):
    result, count = re.subn(pattern, lambda m: replacement(m), text, flags=re.MULTILINE)
    if count != 1:
        raise ValueError("找不到或重複的欄位：" + label)
    return result


def skill(text):
    match = re.match(r'\A---\r?\n(.*?)^---\s*$', text, re.M | re.S)
    if not match:
        raise ValueError("找不到 frontmatter")
    front = match.group(1)
    pattern = r'^description: >\s*\r?\n((?:[ \t]+[^\r\n]*\r?\n)+)'
    def change(m):
        body = m.group(1)
        boundary = re.search(r'(?m)^  Use for\b', body)
        if not boundary:
            raise ValueError("找不到 Use for 分界")
        ending = '\r\n' if '\r\n' in m.group(0) else '\n'
        new_body = '  ' + INTRO + ending + body[boundary.start():]
        # YAML 摺疊格式的非空一般文字行以空格連接，結尾的換行保留。
        lines = new_body.splitlines()
        if any(not line.startswith('  ') or not line.strip() or line.startswith('   ') for line in lines):
            raise ValueError("description 格式無法安全計算長度")
        value = ' '.join(line[2:] for line in lines) + '\n'
        if len(value) > 1024:
            raise ValueError("description 超過 1024 字元：" + str(len(value)))
        return 'description: >' + ending + new_body
    new_front = replace_one(front, pattern, change, 'description')
    return text[:match.start(1)] + new_front + text[match.end(1):]


def yaml_settings(text):
    for key, value in [('short_description', SHORT), ('default_prompt', PROMPT)]:
        pattern = r'^(  ' + key + r':\s*)"(?:[^"\\]|\\.)*"(?=\r?$)'
        text = replace_one(text, pattern, lambda m: m.group(1) + json.dumps(value, ensure_ascii=False), key)
    return text


def plugin(text):
    data = json.loads(text)
    if not isinstance(data.get('interface'), dict):
        raise ValueError('找不到 interface')
    for key in JSON_VALUES:
        target = data if key == 'description' else data['interface']
        if key not in target:
            raise ValueError('找不到欄位：' + key)
    string = r'"(?:[^"\\]|\\.)*"'
    for key, value in JSON_VALUES.items():
        val_pattern = r'\[\s*(?:' + string + r'\s*,\s*){2}' + string + r'\s*\]' if key == 'defaultPrompt' else string
        pattern = r'("' + key + r'"\s*:\s*)(' + val_pattern + r')'
        def change(m):
            if key == 'defaultPrompt':
                old = m.group(2)
                values = iter(value)
                return m.group(1) + re.sub(string, lambda _: json.dumps(next(values), ensure_ascii=False), old)
            return m.group(1) + json.dumps(value, ensure_ascii=False)
        text = replace_one(text, pattern, change, key)
    json.loads(text)
    return text


def main():
    if len(sys.argv) != 2:
        print('用法：python3 zh-TW/apply_zh_descriptions.py .', file=sys.stderr)
        return 2
    root = Path(sys.argv[1])
    dirs = [root / 'skills/academic-research-suite', root / 'plugins/ars-codex/skills/academic-research-suite']
    jobs = [(p / 'SKILL.md', skill) for p in dirs]
    jobs += [(p / 'agents/openai.yaml', yaml_settings) for p in dirs]
    jobs.append((root / 'plugins/ars-codex/.codex-plugin/plugin.json', plugin))
    errors = []
    for path, transform in jobs:
        try:
            old = path.read_bytes()
            new = transform(old.decode('utf-8')).encode('utf-8')
            if new != old:
                path.write_bytes(new)
                print('已更新：' + str(path))
            else:
                print('沒有變更：' + str(path))
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append((path, exc))
    for path, exc in errors:
        print('未寫入：{}（{}）'.format(path, exc), file=sys.stderr)
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
