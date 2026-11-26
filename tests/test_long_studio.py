from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skills" / "webnovel-long-studio"
SCRIPTS_DIR = SKILL_DIR / "scripts"


class WebnovelLongStudioTests(unittest.TestCase):
    def test_init_lint_and_ranged_export_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "long_proj"
            r_init = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SCRIPTS_DIR / "init_long_project.py"),
                    "--root",
                    str(root),
                    "--title",
                    "旧城诡律",
                    "--platform",
                    "fanqie",
                    "--genre",
                    "都市诡异",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(r_init.returncode, 0, r_init.stderr)
            for name in (
                "00_书名简介与世界观卡.md",
                "01_人物卡与冲突网.md",
                "02_时间线与状态表.md",
                "03_伏笔与阶段复盘本.md",
                "阶段细纲/第001-010章_开篇阶段.md",
            ):
                self.assertTrue((root / name).exists(), f"Missing {name}")

            # Populate character card for name-drift check
            char_card = root / "01_人物卡与冲突网.md"
            char_card.write_text(
                "# 人物卡与冲突网\n\n"
                "| 角色名 | 定位 |\n|---|---|\n"
                "| 林枫 | 主角 |\n"
                "| 苏婉 | 搭档 |\n",
                encoding="utf-8",
            )

            chapters_dir = root / "正文"
            (chapters_dir / "第001章_夜班来电.md").write_text(
                "# 第1章 夜班来电\n\n"
                "凌晨两点，保安室的座机响了第三声。\n"
                "林枫捏着冷透的茶杯，盯着来电显示上那串本该停机的号码。\n\n"
                "“别接。”苏婉从门缝里探出半张脸，袖口还沾着雨气，“昨晚值班时，林风便接了这通电话，当晚就不见了。”\n\n"
                "林枫没有松手，反而按下了免提键。\n",
                encoding="utf-8",
            )
            (chapters_dir / "第002章_四楼铁门.md").write_text(
                "# 第2章 四楼铁门\n\n"
                "电梯在四楼停住时，楼道灯闪了两下。\n\n"
                "林枫摸出兜里那枚发烫的铜钥匙，抬脚跨出门槛。\n\n"
                "“里面有人在敲铁门。”苏婉压低声音，指尖指向走廊尽头。\n",
                encoding="utf-8",
            )
            (chapters_dir / "第003章_第二把钥匙.md").write_text(
                "# 第3章 第二把钥匙\n\n"
                "铁门后没有住户，只有一张贴满封条的旧值班表。\n\n"
                "林枫翻到最后一页，发现自己名字下面多了一行刚干的红字。\n",
                encoding="utf-8",
            )

            r_lint = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SCRIPTS_DIR / "lint_long_webnovel.py"),
                    "--dir",
                    str(chapters_dir),
                    "--platform",
                    "fanqie",
                    "--char-card",
                    str(char_card),
                    "--json",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(r_lint.returncode, 0, r_lint.stderr)
            payload = json.loads(r_lint.stdout)
            self.assertEqual(payload["files_scanned"], 3)
            # Name drift 林枫 -> 林风 should be flagged in ch1
            ch1_codes = {a["code"] for a in payload["results"][0]["advisories"]}
            self.assertIn("character_name_typo_drift", ch1_codes)

            # Export ranged chapters 1-2 only
            out_docx = root / "交付" / "旧城诡律_签约包.docx"
            out_txt = root / "交付" / "旧城诡律_签约包.txt"
            r_exp = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SCRIPTS_DIR / "export_long.py"),
                    "--chapters-dir",
                    str(chapters_dir),
                    "--out-docx",
                    str(out_docx),
                    "--out-txt",
                    str(out_txt),
                    "--title",
                    "旧城诡律",
                    "--range",
                    "1-2",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(r_exp.returncode, 0, r_exp.stderr)
            self.assertTrue(out_docx.exists())
            self.assertTrue(out_txt.exists())

            txt = out_txt.read_text(encoding="utf-8")
            self.assertIn("第1章 夜班来电", txt)
            self.assertIn("第2章 四楼铁门", txt)
            self.assertNotIn("第3章 第二把钥匙", txt)
            # Single-newline Markdown input stays split as distinct paragraphs (never glued)
            self.assertIn("凌晨两点，保安室的座机响了第三声。\n\n林枫捏着冷透的茶杯", txt)

            # Verify DOCX Normal style was not mutated into custom font
            doc = Document(str(out_docx))
            self.assertIsNone(doc.styles["Normal"].font.name)

    def test_export_blocks_heading_workbench_leak(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ch_dir = root / "正文"
            ch_dir.mkdir()
            (ch_dir / "第001章_测试.md").write_text(
                "# 第1章 [待补充]\n\n正文第一段。\n",
                encoding="utf-8",
            )
            r_exp = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SCRIPTS_DIR / "export_long.py"),
                    "--chapters-dir",
                    str(ch_dir),
                    "--out-txt",
                    str(root / "out.txt"),
                    "--title",
                    "测试",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertNotEqual(r_exp.returncode, 0)


if __name__ == "__main__":
    unittest.main()
