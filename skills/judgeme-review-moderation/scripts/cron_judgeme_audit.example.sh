#!/bin/zsh
# 通用 Judge.me 混合省 Token 定时巡检模板（macOS crontab 推荐：0 8,20 * * *）
# 架构：
#   1) 0 Token：纯 Python 按 state.json 增量拉取并跳过已隐藏评、跑确定性规则初筛
#   2) 无新增公开评价 → 直接退出（0 Token，零打扰）
#   3) 有新增公开评价 → 调用空上下文轻量模型（如 agy --model flash）做 AI 语义级商品匹配 + SEO/GEO 复核并发送邮件
#
# 使用方式：复制为 cron_judgeme_audit.sh，替换下方 <...> 占位符后 chmod +x 并写入 crontab。

set -euo pipefail

export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/opt/homebrew/bin:$PATH"

WORKDIR="<YOUR_WORKSPACE_DIR>"
SCRIPT="$WORKDIR/skills/judgeme-review-moderation/scripts/audit_judgeme_reviews.py"
ENV_FILE="<PATH_TO_YOUR_LOCAL_.env>"
RULES_FILE="<PATH_TO_YOUR_MODERATION_RULES.json>"
OUT_DIR="$WORKDIR/output"
LATEST_JSON="$OUT_DIR/latest_run.json"
LOG_FILE="$OUT_DIR/cron.log"
LOCK_DIR="/tmp/shopify_judgeme_audit.lock"
RECIPIENT="<YOUR_EMAIL@example.com>"
AGENT_CLI="agy"

mkdir -p "$OUT_DIR"

if ! mkdir "$LOCK_DIR" 2>/dev/null; then
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [SKIP] 上一次任务仍在运行" >> "$LOG_FILE"
  exit 0
fi
trap 'rmdir "$LOCK_DIR" 2>/dev/null || true' EXIT

cd "$WORKDIR"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] [START] 开始 Judge.me 增量巡检" >> "$LOG_FILE"

if ! /usr/bin/python3 "$SCRIPT" --incremental --env "$ENV_FILE" --config "$RULES_FILE" --output-dir "$OUT_DIR" >> "$LOG_FILE" 2>&1; then
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] Python 巡检脚本执行失败" >> "$LOG_FILE"
  exit 1
fi

ACTIVE_COUNT=$(/usr/bin/python3 -c "import json; print(json.load(open('$LATEST_JSON')).get('active_scanned', 0))")
JSON_PATH=$(/usr/bin/python3 -c "import json; print(json.load(open('$LATEST_JSON')).get('json_path', ''))")
MD_PATH=$(/usr/bin/python3 -c "import json; print(json.load(open('$LATEST_JSON')).get('md_path', ''))")

if [ "$ACTIVE_COUNT" -eq 0 ]; then
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [DONE] 无新增公开评价，0 Token 跳过 AI 复核与发信。" >> "$LOG_FILE"
  exit 0
fi

PROMPT="你是独立站评价风控与 SEO/GEO 审核专家。请读取以下两份文件完成增量复核：
1) 规则初筛报告：$MD_PATH
2) 本次全部新增公开评价原文 JSON（字段 all_active_reviews）：$JSON_PATH

要求：
- 逐条做 AI 语义级「商品-内容匹配度」复核（排查属性级不符、隐性垃圾/水军、隐性下单故障线索）；
- 严守 FTC 合规（真实已购差评绝不删评，给出自然美式英文公开回复建议）；
- 每条预警必须包含 Judge.me 后台可直接搜索的「完整标题 + 完整邮箱 + 作者 + 商品名」及 SEO/GEO 影响；
- 写入 /tmp/judgeme_email.md 后调用 gmail mutate send 发给 $RECIPIENT，并清理临时文件。"

"$AGENT_CLI" -p "$PROMPT" \
  --model flash \
  --effort low \
  --mode auto \
  --dangerously-skip-permissions \
  --print-timeout 180s >> "$LOG_FILE" 2>&1

echo "[$(date '+%Y-%m-%d %H:%M:%S')] [DONE] AI 语义复核与邮件通知完成。" >> "$LOG_FILE"
