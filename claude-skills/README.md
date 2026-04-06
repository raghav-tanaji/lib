# Claude Code Skills Collection

A collection of reusable Claude Code skills for Salesforce engineering workflows.

## Available Skills

### 📋 [GUS Work Item Auto-Formatter](./gus-update-workitem/)

Transform verbose GUS updates into sharp, actionable bullet points with automatic action items and ETAs.

**Features:**
- Sharp, crisp bullet points (strips verbose language)
- Automatic action item extraction with owners and ETAs
- Smart date conversion (relative → absolute)
- Perfect HTML formatting for GUS
- Instant preview of updates

**Quick Install:**
```bash
cd ~/.claude/skills
ln -s ~/Desktop/gitrepos/lib/claude-skills/gus-update-workitem gus-update-workitem
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

**Usage:**
```
W-12345678: Budget approved by finance. Kannan gave go-ahead. Deploy Friday.
```

**Time Saved:** ~5 minutes per update

**Full Documentation:** [gus-update-workitem/README.md](./gus-update-workitem/README.md)

---

### 🔄 [Meeting to GUS Work Items](./meeting-to-gus/)

Automatically process Google Meet transcripts and create/update GUS work items with meeting notes, action items, and decisions.

**Features:**
- Searches Google Meet transcripts by meeting name and date
- Extracts W-numbers, action items, decisions, and blockers
- Maps meeting topics to existing work items
- Creates new work items for unmatched topics
- Appends formatted meeting notes to GUS work items
- Optional theme tagging

**Quick Install:**
```bash
cd ~/.claude/skills
ln -s ~/Desktop/gitrepos/lib/claude-skills/meeting-to-gus meeting-to-gus
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

**Usage:**
```
/meeting-to-gus
Meeting: MLM daily sync from last Thursday
Theme: AI-Model-Automation-FY27
```

**Time Saved:** ~30-60 minutes per meeting sync

**Full Documentation:** [meeting-to-gus/README.md](./meeting-to-gus/README.md)

---

## Installation

### Option 1: Clone Repository
```bash
cd ~/Desktop/gitrepos
git clone https://git.soma.salesforce.com/raghav-tanaji/lib.git
```

### Option 2: Symlink Specific Skill
```bash
cd ~/.claude/skills
ln -s ~/Desktop/gitrepos/lib/claude-skills/gus-update-workitem gus-update-workitem
```

### Option 3: Copy Skill
```bash
cp -r ~/Desktop/gitrepos/lib/claude-skills/gus-update-workitem ~/.claude/skills/
```

## Contributing

Have a useful Claude Code skill? Add it to this collection!

1. Create a new directory under `claude-skills/`
2. Include these files:
   - `SKILL.md` - Processing logic for Claude (with YAML frontmatter)
   - `examples.md` - Example inputs and outputs
   - `README.md` - Feature overview and quick start
   - `TEAM_SETUP.md` - Setup guide for new users
3. Update this README with your skill
4. Submit a PR or commit directly

### Skill Structure

```
claude-skills/
└── your-skill-name/
    ├── README.md           # Feature overview
    ├── SKILL.md            # Claude processing logic (with frontmatter)
    ├── examples.md         # Examples
    ├── TEAM_SETUP.md       # Quick setup guide
    └── docs/              # Supporting docs (optional)
```

## Support

**Questions?** Reach out in:
- Slack: #model-serving-team
- Email: raghav.tanaji@salesforce.com
- Issues: Create an issue in this repo

## License

MIT License - See individual skill directories for details.

---

**Built with ❤️ for Salesforce Engineering**
