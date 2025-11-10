# Checkpoint: Validate Current Implementation State

You are performing a comprehensive validation checkpoint of the current implementation state. This command helps ensure everything is working correctly before proceeding with additional changes.

## Step 1: Locate Current Instance and Load Context

```bash
# Find the active instance directory
INSTANCE_DIR=$(ls -t claude-code-storage/claude-instance-* | head -1)
echo "Validating instance: $INSTANCE_DIR"

# Load current progress
cat "$INSTANCE_DIR/CHECKPOINT_LOG.md"
echo ""
echo "=== MICRO PLAN STATUS ==="
cat "$INSTANCE_DIR/MICRO_PLAN.md"
```

Review the current state and identify:
- Last completed micro-task
- Current implementation phase
- Remaining tasks in plan
- Any pending validation items

## Step 2: System State Validation

### Git Status Check
```bash
echo "=== GIT STATUS ==="
git status --porcelain
echo ""
echo "=== RECENT COMMITS ==="
git log --oneline -5
echo ""
echo "=== UNCOMMITTED CHANGES ==="
git diff --stat
```

### File Integrity Check
Verify all modified files are in good state:
```bash
echo "=== SYNTAX VALIDATION ==="
# Adjust these commands for your tech stack
npm run build --dry-run 2>&1 | tee "$INSTANCE_DIR/validation/syntax_check.txt"
# OR for Python: python -m py_compile $(git diff --name-only HEAD | grep '\.py$')
# OR for Go: go vet $(git diff --name-only HEAD | grep '\.go$')
```

### Dependency Check
```bash
echo "=== DEPENDENCY VALIDATION ==="
# Check for any broken imports or missing dependencies
npm run check-deps 2>&1 || echo "No dependency check available"
```

## Step 3: Test Suite Validation

Run comprehensive tests based on changes made:

### Unit Tests
```bash
echo "=== UNIT TEST RESULTS ==="
# Run tests for all modified components
MODIFIED_FILES=$(git diff --name-only HEAD)
for file in $MODIFIED_FILES; do
    # Find corresponding test files
    TEST_FILE=$(echo "$file" | sed 's/\(.*\)\.\(.*\)/\1.test.\2/' | sed 's/\(.*\)\.\(.*\)/\1.spec.\2/')
    if [ -f "$TEST_FILE" ]; then
        echo "Testing $file via $TEST_FILE"
        npm test "$TEST_FILE" 2>&1 | tee -a "$INSTANCE_DIR/validation/unit_test_results.txt"
    fi
done
```

### Integration Tests
```bash
echo "=== INTEGRATION TEST RESULTS ==="
# Run integration tests for affected modules
npm run test:integration 2>&1 | tee "$INSTANCE_DIR/validation/integration_test_results.txt"
```

### Critical Path Tests
```bash
echo "=== SMOKE TEST RESULTS ==="
# Quick validation of critical functionality
npm run test:smoke 2>&1 | tee "$INSTANCE_DIR/validation/smoke_test_results.txt"
```

## Step 4: Performance and Security Validation

### Performance Check
```bash
echo "=== PERFORMANCE VALIDATION ==="
# Quick performance check for modified endpoints/functions
if command -v ab >/dev/null 2>&1; then
    # Start test server if needed
    npm run start:test &
    SERVER_PID=$!
    sleep 3
    
    # Test key endpoints
    echo "Testing response times..."
    ab -n 10 -c 1 http://localhost:3000/health 2>&1 | grep "Time per request" | tee "$INSTANCE_DIR/validation/performance_results.txt"
    
    # Cleanup
    kill $SERVER_PID 2>/dev/null
else
    echo "Performance testing tools not available"
fi
```

### Security Scan
```bash
echo "=== SECURITY VALIDATION ==="
# Run security scans if available
if command -v npm audit >/dev/null 2>&1; then
    npm audit --audit-level=moderate 2>&1 | tee "$INSTANCE_DIR/validation/security_scan.txt"
fi

# Check for common security issues in modified files
MODIFIED_FILES=$(git diff --name-only HEAD)
echo "Scanning modified files for security patterns..."
grep -n -E "(password|secret|token|key)" $MODIFIED_FILES 2>/dev/null | tee "$INSTANCE_DIR/validation/security_patterns.txt" || echo "No security patterns found"
```

## Step 5: Generate Comprehensive Status Report

Analyze all validation results and create summary:

```markdown
# Checkpoint Validation Report
Generated: $(date)
Instance: $INSTANCE_DIR

## Current Implementation Status

### Progress Summary
- **Phase**: [Current phase from micro-plan]
- **Tasks Completed**: X of Y
- **Last Completed**: Task N - [description]
- **Next Task**: Task N+1 - [description]
- **Overall Progress**: X% complete

### Change Summary
- **Files Modified**: X files
- **Lines Added**: +XXX
- **Lines Removed**: -XX
- **Net Change**: +XXX lines

## Validation Results

### ✅ Passed Validations
- **Syntax**: All files compile successfully
- **Unit Tests**: XX/XX passing (100%)
- **Integration Tests**: X/X passing (100%)
- **Performance**: Within acceptable ranges
- **Security**: No new vulnerabilities detected

### ⚠️ Warnings
- [List any non-critical issues found]

### ❌ Failed Validations  
- [List any critical issues that must be addressed]

## Risk Assessment

### Current Risk Level: [LOW/MEDIUM/HIGH]
- **Blast Radius**: [Assessment of potential impact]
- **Rollback Complexity**: [How easy is it to undo current changes]
- **Test Coverage**: [Confidence level in test coverage]

### Next Task Risk: [LOW/MEDIUM/HIGH]
- **Reason**: [Why this risk level]
- **Mitigation**: [Suggested approach]

## Recommendations

### If All Validations Passed:
✅ **SAFE TO PROCEED** with next micro-task
- No critical issues detected
- System remains stable
- Ready for next implementation step

### If Warnings Present:
⚠️ **PROCEED WITH CAUTION**
- Address warnings before high-risk tasks
- Consider additional testing
- Monitor closely during next steps

### If Failures Present:
❌ **STOP - Issues Must Be Resolved**
- Critical problems detected
- Recommend rollback or immediate fixes
- Do not proceed until resolved

## Next Action Options

1. **[CONTINUE]** - Proceed to next micro-task
2. **[PAUSE]** - Stop here for extended review
3. **[ROLLBACK]** - Undo recent changes to last stable checkpoint
4. **[DEBUG]** - Investigate and fix current issues
5. **[ADJUST_PLAN]** - Modify remaining micro-tasks based on learnings

## Rollback Information

**Last Safe Checkpoint**: Checkpoint [X] at [timestamp]
**Quick Rollback Command**: 
```bash
cd "$INSTANCE_DIR" && bash rollback_points/quick_rollback_to_checkpoint_X.sh
```

**Emergency Rollback** (if system is broken):
```bash
git reset --hard [last_stable_commit]
```
```

## Step 6: Wait for User Direction

**🚩 CHECKPOINT COMPLETE**

The validation is complete. Please review the results above and choose your next action:

- **Type "continue"** to proceed with the next micro-task
- **Type "pause"** to stop here and review manually  
- **Type "rollback"** to undo recent changes
- **Type "debug"** to investigate any issues
- **Type "adjust"** to modify the remaining plan

**I will wait for your explicit confirmation before taking any further action.**

## Step 7: Execute Based on User Choice

### If User Chooses "continue":
- Update checkpoint log with successful validation
- Prepare for next micro-task
- Execute `/task_micro [next_task_number]`

### If User Chooses "pause":
- Save current state
- Create resumption instructions
- Document stopping point for later reference

### If User Chooses "rollback":
- Execute rollback procedure
- Validate rollback was successful
- Present options for next steps

### If User Chooses "debug":
- Focus on failed validations
- Provide debugging assistance
- Offer fix suggestions

### If User Chooses "adjust":
- Review remaining micro-tasks
- Suggest plan modifications
- Update MICRO_PLAN.md based on learnings

## Error Recovery

If validation fails at any step:

1. **Capture Error Details**
   ```bash
   echo "Error occurred during validation:" | tee "$INSTANCE_DIR/validation/error_log.txt"
   echo "Timestamp: $(date)" >> "$INSTANCE_DIR/validation/error_log.txt"  
   echo "Step: [current step]" >> "$INSTANCE_DIR/validation/error_log.txt"
   echo "Details: [error details]" >> "$INSTANCE_DIR/validation/error_log.txt"
   ```

2. **Assess Impact**
    - Is the system still functional?
    - Can we continue with degraded functionality?
    - Do we need to rollback immediately?

3. **Present Options**
    - Fix the immediate issue
    - Rollback to last stable state
    - Adjust plan to work around the issue
    - Escalate for manual intervention

Remember: The checkpoint system is designed to give you confidence and control. Never hesitate to pause, rollback, or adjust the plan if something doesn't feel right.