# Execute Single Micro-Task: $ARGUMENTS

You are executing a single micro-task from the current implementation plan. Follow this structured approach to ensure safe, validated changes.

## Step 1: Load Context and Validate Prerequisites

First, locate the current instance directory and load the micro-plan:

```bash
# Find the latest instance directory
INSTANCE_DIR=$(ls -t claude-code-storage/claude-instance-* | head -1)
echo "Working in: $INSTANCE_DIR"

# Load the micro-plan
cat "$INSTANCE_DIR/MICRO_PLAN.md"
```

Identify micro-task $ARGUMENTS and verify:
- [ ] All prerequisite tasks are completed
- [ ] Dependencies are satisfied
- [ ] Current system state is ready
- [ ] Required files exist and are accessible

## Step 2: Pre-Execution Baseline

Before making any changes:

```bash
# Create rollback point
ROLLBACK_POINT="$INSTANCE_DIR/rollback_points/point_$ARGUMENTS.json"
echo "Creating rollback point: $ROLLBACK_POINT"

# Save current git state
git status --porcelain > "$INSTANCE_DIR/validation/pre_task_$ARGUMENTS.txt"

# Run baseline tests for affected components
# (Commands will be specific to your project's test setup)
```

Document the current state:
- Files that will be modified
- Current test status
- System performance baseline

## Step 3: Execute Micro-Task

Implement the specific micro-task following these constraints:
- **Maximum 2 files** modified
- **Follow patterns** identified in investigation phase
- **Maintain rollback capability** - make changes incrementally
- **Document rationale** for implementation choices

For each file change:
1. Explain what you're changing and why
2. Show the specific changes being made
3. Ensure changes align with the micro-task specification

## Step 4: Post-Execution Validation

After implementation, run comprehensive validation:

### Syntax and Compilation Check
```bash
# Check syntax (adjust for your language/framework)
npm run build --dry-run
# OR
python -m py_compile modified_file.py
# OR  
tsc --noEmit
```

### Test Validation
```bash
# Run unit tests for modified components
npm test -- --testPathPattern="modified_components"

# Run integration tests for affected interfaces  
npm run test:integration -- --grep="affected_interfaces"

# Quick smoke test for critical paths
npm run test:smoke
```

### Performance Check
```bash
# Quick performance validation (if applicable)
time npm run start:test-server &
sleep 5
curl -w "@curl-format.txt" http://localhost:3000/health
pkill -f "test-server"
```

## Step 5: Update Tracking

Update the checkpoint log with results:

```bash
# Update checkpoint log
echo "| $(date +%H:%M) | Task $ARGUMENTS | ✅ Complete | ${DURATION}min | $(cat validation_summary.txt) |" >> "$INSTANCE_DIR/CHECKPOINT_LOG.md"

# Save validation results
cp validation_results.txt "$INSTANCE_DIR/validation/task_$ARGUMENTS_validation.txt"

# Create rollback information
cat > "$ROLLBACK_POINT" << EOF
{
  "task_number": "$ARGUMENTS",
  "timestamp": "$(date -Iseconds)",
  "files_modified": [$(git diff --name-only HEAD | jq -R . | paste -sd,)],
  "git_commit_before": "$(git rev-parse HEAD)",
  "rollback_commands": [
    "git checkout HEAD -- $(git diff --name-only HEAD | tr '\n' ' ')"
  ],
  "validation_passed": true,
  "notes": "Micro-task completed successfully"
}
EOF
```

## Step 6: User Confirmation Gate

Present results and wait for approval:

### Results Summary
Show:
- ✅ **Changes Made**: List files modified and key changes
- ✅ **Tests Status**: All validation results
- ✅ **Risk Assessment**: Confirm risk level was accurate
- ✅ **Next Step**: What micro-task comes next

### Validation Evidence
```
## Micro-Task $ARGUMENTS Validation Results

### Files Modified
- `src/services/auth.service.ts` - Added JWT token generation
- `src/types/auth.types.ts` - Added TokenPayload interface

### Test Results  
- Unit Tests: 12/12 ✅ PASS
- Integration Tests: 3/3 ✅ PASS  
- Performance: 95ms response (target: <100ms) ✅ PASS

### Risk Validation
- Expected Risk Level: MEDIUM
- Actual Issues: None detected
- Blast Radius: Confirmed limited to auth module

### Rollback Ready
- Rollback point created: point_$ARGUMENTS.json
- One-command rollback available
- No data migrations required
```

**🚩 CHECKPOINT: Micro-Task $ARGUMENTS Complete**

**Please confirm to proceed:**
- ✅ **PROCEED**: Continue to next micro-task
- 🔄 **ADJUST**: Modify current implementation
- ⏪ **ROLLBACK**: Undo this micro-task
- ⏸️ **PAUSE**: Stop here for extended review

**Your choice will determine the next action.**

## Step 7: Next Action Based on User Input

Based on user response:

### If PROCEED:
- Update status to completed in micro-plan
- Move to next micro-task or checkpoint
- Maintain momentum

### If ADJUST:
- Keep current rollback point
- Modify implementation based on feedback
- Re-run validation

### If ROLLBACK:
- Execute rollback commands from rollback point
- Clean up any side effects
- Reset to previous stable state
- Document reason for rollback

### If PAUSE:
- Save current state for resumption
- Provide resume instructions
- Document stopping point

## Error Handling

If any step fails:
1. **Stop immediately** - don't proceed to next step
2. **Capture error details** - logs, stack traces, etc.
3. **Assess impact** - what broke and why
4. **Offer options**:
    - Debug and fix current issue
    - Rollback to last stable state
    - Adjust plan to avoid the issue
    - Escalate to user for guidance

## Success Criteria

Micro-task is considered successful when:
- [ ] All files compile without errors
- [ ] All specified tests pass
- [ ] Performance within acceptable range
- [ ] No unintended side effects detected
- [ ] Rollback point created successfully
- [ ] User confirms satisfaction with results

Remember: The goal is steady, confident progress through tiny, well-validated steps. Each micro-task should leave the system in a demonstrably better state than before.