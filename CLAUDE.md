# CLAUDE.md - AI Assistant Guide for ClaudeCodeBuilder

**Last Updated:** 2025-11-13
**Repository:** mfreedm52/ClaudeCodeBuilder
**Current Branch:** claude/claude-md-mhxwc683w5fau17l-01UTn5DxaB9JTZ6ojqhJsSye

## Repository Overview

ClaudeCodeBuilder is a repository designed for building and developing projects with Claude AI assistance. This is currently a minimal repository in its initial stages, providing a foundation for future development.

### Current State
- **Stage:** Initial setup
- **Files:** README.md (basic project identifier)
- **Git:** Initialized with initial commit (b81b420)

## Project Structure

```
ClaudeCodeBuilder/
├── .git/                 # Git version control
├── README.md            # Basic repository description
└── CLAUDE.md           # This file - AI assistant guide
```

### Planned Structure
As the project grows, consider organizing code into:
- `/src` - Source code
- `/docs` - Documentation
- `/tests` - Test files
- `/scripts` - Build and utility scripts
- `/examples` - Example usage and demos

## Development Workflow

### Git Branch Strategy

**Active Development Branch:** `claude/claude-md-mhxwc683w5fau17l-01UTn5DxaB9JTZ6ojqhJsSye`

#### Branch Naming Convention
- Feature branches should start with `claude/` prefix
- Branch names should include session identifiers for tracking
- Example: `claude/feature-name-[session-id]`

#### Git Operations Best Practices

**Pushing Changes:**
```bash
git push -u origin claude/claude-md-mhxwc683w5fau17l-01UTn5DxaB9JTZ6ojqhJsSye
```
- Always use `-u` flag for tracking
- Branch must start with `claude/` and end with matching session ID
- Retry up to 4 times with exponential backoff (2s, 4s, 8s, 16s) on network errors

**Fetching/Pulling:**
```bash
git fetch origin <branch-name>
git pull origin <branch-name>
```
- Prefer specific branch fetches
- Use same retry logic for network failures

### Commit Guidelines

**Commit Message Format:**
```
<type>: <brief description>

<detailed explanation if needed>
```

**Types:**
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `test:` - Test additions or modifications
- `chore:` - Maintenance tasks
- `style:` - Code style/formatting changes

**Examples:**
```bash
git commit -m "feat: Add user authentication module"
git commit -m "docs: Update CLAUDE.md with project structure"
git commit -m "fix: Resolve configuration loading issue"
```

## AI Assistant Guidelines

### Core Principles

1. **Clarity Over Brevity**
   - Provide clear, comprehensive explanations
   - Include context and reasoning for decisions
   - Document assumptions and constraints

2. **Incremental Development**
   - Break large tasks into manageable steps
   - Use TodoWrite tool for task tracking
   - Mark tasks complete promptly and accurately

3. **Code Quality Standards**
   - Write clean, readable code
   - Follow existing patterns and conventions
   - Include appropriate comments and documentation
   - Prioritize security (avoid OWASP Top 10 vulnerabilities)

4. **Communication**
   - No emojis unless explicitly requested
   - Use markdown formatting for structure
   - Reference code with `file_path:line_number` pattern
   - Output text directly (not via bash echo)

### Tool Usage Priorities

**File Operations:**
- ✅ Use `Read` tool for reading files (not `cat`)
- ✅ Use `Edit` tool for modifying files (not `sed/awk`)
- ✅ Use `Write` tool for creating files (not `echo >`)
- ✅ Use `Glob` for finding files by pattern
- ✅ Use `Grep` for searching file contents

**Code Exploration:**
- Use `Task` tool with `subagent_type=Explore` for open-ended codebase exploration
- Use direct tools only for specific, known targets
- Run independent operations in parallel when possible

**Version Control:**
- Never skip hooks or use `--no-verify`
- Avoid `--amend` unless explicitly requested or fixing pre-commit issues
- Never force push to main/master without explicit permission
- Check authorship before amending: `git log -1 --format='%an %ae'`

### Security Considerations

**Always watch for:**
- Command injection vulnerabilities
- XSS (Cross-Site Scripting)
- SQL injection
- Improper input validation
- Insecure authentication/authorization
- Sensitive data exposure
- Inadequate cryptography
- Security misconfiguration

**If insecure code is written:**
- Immediately acknowledge the issue
- Fix it before proceeding
- Document the security concern

### Task Management with TodoWrite

**Required for:**
- Complex multi-step tasks (3+ steps)
- Non-trivial implementations
- Multiple user-provided tasks
- Any task requiring planning

**Todo States:**
- `pending` - Not yet started
- `in_progress` - Currently working (ONLY ONE at a time)
- `completed` - Fully finished

**Todo Format:**
```json
{
  "content": "Imperative form: Run tests",
  "status": "pending",
  "activeForm": "Present continuous: Running tests"
}
```

**Best Practices:**
- Create todos before starting complex work
- Mark ONE task as in_progress at a time
- Complete tasks immediately when finished
- Don't batch completions
- Only mark complete when FULLY done (tests pass, no errors)

### Development Patterns

#### Starting New Features
1. Create todo list for feature steps
2. Research existing code patterns
3. Implement incrementally
4. Test as you go
5. Document new functionality
6. Commit with clear messages

#### Fixing Bugs
1. Reproduce the issue
2. Identify root cause
3. Implement fix
4. Verify fix works
5. Check for similar issues
6. Add tests if appropriate

#### Refactoring Code
1. Understand current implementation
2. Plan refactoring approach
3. Make changes incrementally
4. Ensure tests still pass
5. Update documentation
6. Verify no regressions

## Conventions and Standards

### Code Style
*To be defined as project grows*

**General Guidelines:**
- Consistent indentation (tabs vs spaces)
- Meaningful variable and function names
- Clear separation of concerns
- DRY (Don't Repeat Yourself) principle
- KISS (Keep It Simple, Stupid) principle

### Documentation Standards

**File-Level Documentation:**
- Purpose and responsibility
- Key interfaces or exports
- Usage examples
- Dependencies

**Function/Method Documentation:**
- Purpose and behavior
- Parameters and return values
- Side effects
- Error conditions

### Testing Approach
*To be defined as testing framework is chosen*

**Recommended:**
- Unit tests for individual components
- Integration tests for component interactions
- End-to-end tests for critical workflows
- Test coverage goals (e.g., 80%+)

## Environment and Dependencies

### Current Setup
- Git version control initialized
- No package manager detected yet (npm/yarn/pnpm)
- No build system configured yet

### Future Considerations
When adding dependencies:
- Document all dependencies in package.json or equivalent
- Pin versions for stability
- Regular dependency updates
- Security vulnerability scanning

## Pull Request Guidelines

### Creating PRs

**When requested:**
1. Analyze all commits in branch (from divergence point)
2. Draft comprehensive PR summary
3. Push to remote if needed: `git push -u origin <branch-name>`
4. Create PR: `gh pr create --title "Title" --body "Body"`

**PR Body Format:**
```markdown
## Summary
- Bullet point 1
- Bullet point 2
- Bullet point 3

## Test Plan
- [ ] Test item 1
- [ ] Test item 2
- [ ] Test item 3
```

### PR Best Practices
- Clear, descriptive title
- Comprehensive summary of changes
- Reference related issues
- Include test plan
- Keep PRs focused and reasonably sized

## Troubleshooting Common Issues

### Git Push Failures
- **403 Error:** Verify branch starts with `claude/` and has correct session ID
- **Network Errors:** Retry with exponential backoff (2s, 4s, 8s, 16s)
- **Rejected Push:** Check if branch is up to date with remote

### Tool Issues
- **Hook Blocks:** Check user hook configuration, adjust actions accordingly
- **File Not Found:** Verify absolute paths, check working directory
- **Permission Denied:** Check file permissions with `ls -la`

## Resources and References

### Claude Code Documentation
- Main Docs: https://docs.claude.com/en/docs/claude-code/
- Docs Map: https://docs.claude.com/en/docs/claude-code/claude_code_docs_map.md

### Git Commands Quick Reference
```bash
# Status and info
git status
git log --oneline
git branch -a
git diff

# Working with branches
git checkout -b <branch-name>
git push -u origin <branch-name>
git fetch origin <branch-name>
git pull origin <branch-name>

# Committing changes
git add <files>
git commit -m "message"
git push
```

## Future Enhancements

As this repository grows, consider updating this document with:

1. **Technology Stack**
   - Programming languages
   - Frameworks and libraries
   - Build tools and bundlers
   - Testing frameworks

2. **Architecture**
   - System design patterns
   - Data flow
   - API contracts
   - Database schema

3. **Deployment**
   - Build process
   - Environment configurations
   - CI/CD pipelines
   - Hosting and infrastructure

4. **Team Conventions**
   - Code review process
   - Release versioning
   - Changelog maintenance
   - Issue tracking workflow

## Contact and Support

For issues or feedback:
- GitHub Issues: Submit to repository issue tracker
- Claude Code Issues: https://github.com/anthropics/claude-code/issues

---

**Note to AI Assistants:** This document should be treated as the authoritative guide for working on this repository. When in doubt, refer to these guidelines. Update this document as the project evolves and new conventions are established.
