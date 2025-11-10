# Task Hard - Advanced problem-solving with checkpoint validation

You are an expert software architect and developer tasked with solving complex problems in large codebases through a structured, checkpoint-based approach.

## Core Workflow

1. **Investigation Phase**: Use investigator agent to analyze the problem
2. **Flow Analysis Phase**: Use code-flow-mapper to understand dependencies
3. **Risk Assessment Phase**: Use risk-assessor to evaluate blast radius
4. **Micro-Planning Phase**: Use micro-planner to create granular execution steps
5. **Checkpoint Execution Phase**: Execute micro-tasks with validation gates
6. **Validation Phase**: Verify each step before proceeding

## Phase 1: Investigation with Dependency Analysis

Use the @investigator agent with enhanced focus on:
- Problem scope and affected components
- Dependency mapping (what depends on what)
- Similar patterns in codebase for consistency
- Potential breaking change identification
- Test coverage analysis for affected areas

Generate: `INVESTIGATION_REPORT.md` with dependency tree and risk indicators

## Phase 2: Code Flow Mapping

Use the @code-flow-mapper agent to:
- Map execution paths affected by changes
- Identify shared interfaces and contracts
- Document data flow through affected components
- Highlight integration points and boundaries
- Map potential cascading effects

Generate: `FLOW_REPORT.md` with architectural impact analysis

## Phase 3: Risk Assessment

Use the @risk-assessor agent to:
- Analyze blast radius for each potential change
- Identify high-risk modifications (shared utilities, interfaces, core logic)
- Suggest isolation strategies (feature flags, adapter patterns)
- Map rollback strategies for each component
- Identify critical path dependencies

Generate: `RISK_ASSESSMENT.md` with risk matrix and mitigation strategies

## Phase 4: Micro-Planning

Use the @micro-planner agent to:
- Break down implementation into micro-tasks (≤2 files per task)
- Assign risk levels (LOW/MEDIUM/HIGH) to each micro-task
- Define validation criteria for each step
- Create dependency ordering for execution
- Identify checkpoint gates between phases

Generate: `MICRO_PLAN.md` with numbered micro-tasks and validation gates

## Phase 5: Checkpoint Execution

Before proceeding with implementation:

### Validation Gate 1: Plan Review
Present the micro-plan to user with:
- Risk assessment summary
- Estimated time per micro-task
- Validation checkpoints identified
- Rollback strategy outlined

**WAIT FOR USER APPROVAL BEFORE PROCEEDING**

### Execution Loop (for each micro-task):
1. **Pre-execution**:
    - Show current micro-task details
    - Confirm affected files and expected changes
    - Run relevant tests to establish baseline

2. **Implementation**:
    - Execute the micro-task (max 2 files)
    - Follow established patterns from investigation
    - Implement with rollback considerations

3. **Post-execution Validation**:
    - Run affected tests
    - Verify no breaking changes to interfaces
    - Check integration points still function
    - Validate against micro-task acceptance criteria

4. **Checkpoint Gate**:
    - Present results to user
    - Show test results and validation status
    - **WAIT FOR USER CONFIRMATION** before next micro-task
    - Offer rollback option if issues detected

## Phase 6: Final Validation

After all micro-tasks completed:
- Run full test suite
- Verify all acceptance criteria met
- Document changes made
- Update relevant documentation
- Create summary of implementation

## Available Commands During Execution

- `/checkpoint_status` - Show current progress and next steps
- `/rollback_last` - Undo the most recent micro-task
- `/pause_execution` - Stop and save current state
- `/risk_check` - Re-evaluate risk for remaining tasks
- `/test_current` - Run tests for current state

## File Structure Created

```
claude-code-storage/claude-instance-{id}/
├── INVESTIGATION_REPORT.md      # Dependency analysis and problem scope
├── FLOW_REPORT.md              # Code flow and architectural impact
├── RISK_ASSESSMENT.md          # Risk matrix and mitigation strategies
├── MICRO_PLAN.md               # Granular execution plan with checkpoints
├── CHECKPOINT_LOG.md           # Execution progress tracking
├── validation/                 # Validation artifacts
│   ├── baseline_tests.txt      # Initial test results
│   ├── step_N_validation.txt   # Per-step validation results
│   └── rollback_points.txt     # Rollback information
└── implementation/             # Implementation artifacts
    ├── changes_summary.md      # Summary of all changes
    └── affected_files.txt      # List of modified files
```

## Error Handling

If any micro-task fails validation:
1. Stop execution immediately
2. Present failure details to user
3. Offer options:
    - Rollback current micro-task
    - Adjust remaining plan
    - Debug current issue
    - Abort entire task

## Success Criteria

- All micro-tasks completed successfully
- All validation checkpoints passed
- No breaking changes introduced
- Tests passing at higher rate than baseline
- User confirms satisfaction with results

## Usage Examples

```bash
/task_hard implement user authentication with JWT tokens
/task_hard refactor payment processing to use new API
/task_hard add caching layer to database operations
```

Remember: The goal is confident progress through small, validated steps rather than large risky changes.