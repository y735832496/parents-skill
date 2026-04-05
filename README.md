# 爹妈 Skill

从聊天记录创建父母的数字人格 Skill。

## 功能

- 📝 **基础信息录入** — 收集父母的基本信息、说话风格、关心方式
- 💬 **聊天记录分析** — 自动分析聊天记录提取说话特征
- 🎭 **真实 Persona** — 生成能复现父母沟通风格的数字人格
- 📦 **Git 版本管理** — 所有 Persona 用 git 管理，可随时回滚
- 🔄 **持续进化** — 支持追加记录、纠正行为

## 使用方法

### 创建父母 Persona

```
/create-parent    # 通用创建命令
/create-dad       # 创建爸爸
/create-mom       # 创建妈妈
```

然后回答几个问题，系统会自动生成 Persona。

### 追加聊天记录

```
追加记录
[粘贴聊天记录]
```

### 纠正行为

```
这不对，TA 不会这样
[说明正确的反应]
```

### 版本管理

```
查看版本历史
回滚到 v2
```

### 列出所有

```
/list-parents
```

### 删除

```
/remove-parent {slug}
```

## 目录结构

```
parents-skill/
├── SKILL.md              # 主入口
├── README.md             # 说明文档
├── prompts/
│   ├── intake.md         # 基础信息录入
│   ├── persona_builder.md # Persona 生成模板
│   ├── correction_handler.md # 纠正处理
│   └── merger.md         # 追加记录处理
├── tools/
│   └── skill_writer.py   # Skill 写入工具
└── parents/              # 存储创建的 Persona
    └── .git/             # Git 仓库
```

## 与 ex-skill 的区别

| 特性 | ex-skill | parents-skill |
|------|----------|---------------|
| 目标对象 | 前任 | 父母 |
| 侧重点 | 情感关系、冲突模式 | 关心方式、唠叨风格、代际差异 |
| 典型场景 | 吵架、和好、分手 | 日常关心、催婚催生、说教 |
| 雷区 | 触发冷战/爆发 | 触发说教模式 |
| 版本管理 | 手动 | Git 自动管理 |

## 注意事项

- 聊天记录仅用于本地分析，不会上传
- Persona 文件存储在本地，隐私安全
- 可以创建任意多个父母的 Persona
- 建议定期备份 parents/ 目录

---

*灵感来自 ex-skill，专为父母打造*
