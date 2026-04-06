# Contributing to GUS Work Item Auto-Formatter

Thank you for your interest in improving this skill! 🎉

## 🐛 Reporting Issues

Found a bug or have a feature request?

1. Check [existing issues](../../issues) first
2. Create a new issue with:
   - Clear title
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment (OS, Claude Code version, SF CLI version)

## 💡 Suggesting Enhancements

Have an idea to make the skill better?

1. Open an issue with "Enhancement:" prefix
2. Describe the problem it solves
3. Provide example input/output
4. Explain why it's valuable

## 🔧 Making Changes

### Setup

```bash
# Fork and clone the repo
git clone https://github.com/YOUR_USERNAME/claude-gus-skill.git
cd claude-gus-skill

# Install to Claude Code
ln -s $(pwd)/gus-update-workitem ~/.claude/skills/gus-update-workitem

# Authenticate with GUS
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

### Making Changes

1. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Update `instructions.md` for processing logic
   - Update `examples.md` with new examples
   - Update `README.md` if user-facing changes

3. **Test your changes**
   - Test with at least 3 different work items
   - Verify date conversions work correctly
   - Check HTML formatting in GUS
   - Ensure action items are extracted properly

4. **Document your changes**
   - Add example to `examples.md`
   - Update relevant documentation
   - Add comments for complex logic

### Code Style

**For instructions.md:**
- Be clear and concise
- Use examples liberally
- Format code blocks with syntax highlighting
- Use bullet points for lists

**For examples:**
- Show both input and output
- Explain what changed and why
- Use realistic work item scenarios
- Include timestamps and dates

### Commit Messages

Use conventional commits:

```
feat: add support for recurring action items
fix: date conversion for "end of quarter"
docs: improve action item examples
refactor: simplify bullet point extraction
```

### Pull Request Process

1. **Update documentation**
   - [ ] README.md (if user-facing)
   - [ ] examples.md (with new example)
   - [ ] CHANGELOG.md (describe change)

2. **Test thoroughly**
   - [ ] Works with W-number input
   - [ ] Works with search term input
   - [ ] Works with natural language
   - [ ] Date conversions are accurate
   - [ ] Action items extracted correctly
   - [ ] HTML formatting is clean

3. **Create PR**
   - Clear title describing the change
   - Description explaining why and how
   - Link to related issue
   - Screenshots if UI-related

4. **Respond to feedback**
   - Address review comments promptly
   - Make requested changes
   - Re-test after changes

## 📋 Enhancement Ideas

Looking for something to work on? Consider these:

### Easy
- Add more date format patterns (e.g., "Q2", "H1")
- Improve verb selection for bullet points
- Add support for more GUS fields
- Enhance error messages

### Medium
- Auto-detect sprint from current date
- Template support for common update types
- Integration with Slack for updates
- Bulk update multiple work items

### Hard
- ML-based action item extraction
- Smart owner detection from context
- Dependency tracking between items
- Automatic ETA suggestions based on history

## 🎯 Areas Needing Improvement

Current known limitations:

1. **Date parsing**
   - "Next quarter" not supported
   - Fiscal year vs calendar year
   - Timezone handling

2. **Action item extraction**
   - Sometimes misses implicit actions
   - Doesn't handle conditional actions well
   - Owner detection could be smarter

3. **Formatting**
   - Limited support for nested bullets
   - Tables not supported
   - Code blocks not handled

4. **Error handling**
   - Better messages for common errors
   - Recovery from partial updates
   - Validation before GUS update

## 🧪 Testing Guidelines

Before submitting:

1. **Test Cases**
   ```bash
   # Test with W-number
   "W-12345678: Budget approved. Deploy Friday."

   # Test with search
   'Update "deployment" work item: Testing done.'

   # Test with natural language
   "Add to the model work item that we're blocked"
   ```

2. **Date Conversion Tests**
   ```bash
   # Relative dates
   today, tomorrow, yesterday
   Monday, Tuesday, etc.
   next week, end of month

   # Verify output has absolute dates
   ```

3. **Action Item Tests**
   ```bash
   # Explicit actions
   "Need to deploy on Friday"

   # Implicit actions
   "Blocked by database issue"

   # Verify ETAs are extracted
   ```

4. **Edge Cases**
   ```bash
   # Empty description
   # Very long description
   # Special characters
   # Multiple @ mentions
   # Multiple dates
   ```

## 📚 Resources

- [Claude Code Documentation](https://docs.anthropic.com/claude/docs)
- [GUS API Documentation](https://gus.lightning.force.com/docs) (internal)
- [Salesforce CLI Reference](https://developer.salesforce.com/docs/atlas.en-us.sfdx_cli_reference.meta/sfdx_cli_reference/)

## 🤝 Code of Conduct

- Be respectful and constructive
- Focus on the problem, not the person
- Assume good intent
- Help others learn and grow

## 📧 Getting Help

Stuck? Need guidance?

- **Slack:** #team-channel (internal)
- **GitHub Issues:** For public discussion
- **Email:** raghav.tanaji@salesforce.com

## 🎉 Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Thanked in team meetings
- Appreciated forever! ❤️

---

Thank you for making GUS updates better for everyone! 🚀
