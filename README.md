# Skills

个人技能集合，包含开发偏好和最佳实践。

## Skills

| Skill | Description |
|-------|-------------|
| [agents-context-generator](./skills/agents-context-generator) | 为软件项目自动创建 AI 友好的开发文档系统，生成 AGENTS.md 和 .agents-context 文档目录 |

## 添加新 Skill

1. 在 `skills/` 目录下创建新的 skill 目录
2. 创建 `SKILL.md` 文件（参考 agents-context-generator）
3. 添加必要的 scripts/references/assets
4. 更新本 README 的 Skills 表格

## 安装

```bash
pnpx skills add zhuchentong/skills --skill='*'
```

## 使用

在项目中创建 AGENTS.md 引用需要的 skills，或让 AI 自动触发。
