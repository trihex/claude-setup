#!/usr/bin/env python3
"""
Enhanced task_hard preparation hook with checkpoint management
Replaces the original task_hard_prep_hook.py with comprehensive state tracking
"""
import os
import sys
import json
import time
import subprocess
from pathlib import Path
from datetime import datetime
import argparse

def get_current_git_commit():
    """Get current git commit hash for rollback reference"""
    try:
        result = subprocess.run(['git', 'rev-parse', 'HEAD'],
                                capture_output=True, text=True, cwd='.')
        return result.stdout.strip() if result.returncode == 0 else "unknown"
    except Exception:
        return "unknown"

def get_git_status():
    """Get current git status for tracking uncommitted changes"""
    try:
        result = subprocess.run(['git', 'status', '--porcelain'],
                                capture_output=True, text=True, cwd='.')
        return result.stdout.strip() if result.returncode == 0 else ""
    except Exception:
        return ""

def get_project_info():
    """Extract basic project information"""
    project_dir = Path.cwd()
    project_name = project_dir.name

    # Try to get more info from package.json, pyproject.toml, etc.
    package_json = project_dir / "package.json"
    if package_json.exists():
        try:
            import json
            with open(package_json) as f:
                data = json.load(f)
                return {
                    "name": data.get("name", project_name),
                    "version": data.get("version", "unknown"),
                    "tech_stack": "Node.js/JavaScript"
                }
        except Exception:
            pass

    pyproject_toml = project_dir / "pyproject.toml"
    if pyproject_toml.exists():
        return {
            "name": project_name,
            "version": "unknown",
            "tech_stack": "Python"
        }

    return {
        "name": project_name,
        "version": "unknown",
        "tech_stack": "Unknown"
    }

def create_checkpoint_structure(instance_dir):
    """Create enhanced directory structure with checkpoint support"""

    # Create main directories
    dirs_to_create = [
        "validation",
        "implementation",
        "checkpoints",
        "rollback_points",
        "reports",
        "logs"
    ]

    for dir_name in dirs_to_create:
        dir_path = instance_dir / dir_name
        dir_path.mkdir(exist_ok=True)

        # Create README files for each directory
        readme_path = dir_path / "README.md"
        if not readme_path.exists():
            readme_content = get_directory_readme(dir_name)
            with open(readme_path, "w") as f:
                f.write(readme_content)

def get_directory_readme(dir_name):
    """Get README content for each directory"""
    readmes = {
        "validation": """# Validation Directory

This directory contains validation artifacts:
- `baseline_tests.txt` - Initial test results before changes
- `step_N_validation.txt` - Validation results for each micro-task
- `syntax_check.txt` - Compilation/syntax validation results
- `performance_results.txt` - Performance test results
- `security_scan.txt` - Security scan results
""",
        "implementation": """# Implementation Directory

This directory tracks implementation artifacts:
- `changes_summary.md` - Summary of all changes made
- `affected_files.txt` - List of modified files
- `migration_notes.md` - Notes about data migrations
- `deployment_notes.md` - Deployment considerations
""",
        "checkpoints": """# Checkpoints Directory

This directory contains checkpoint validation artifacts:
- Major validation points during implementation
- System state snapshots
- Integration test results
""",
        "rollback_points": """# Rollback Points Directory

This directory contains rollback information:
- `point_N.json` - Rollback metadata for each micro-task
- `quick_rollback_scripts/` - Quick rollback shell scripts
- `emergency_rollback.sh` - Emergency full rollback
""",
        "reports": """# Reports Directory

This directory contains generated reports:
- Investigation reports from agents
- Flow analysis reports  
- Risk assessment reports
- Micro-task planning reports
""",
        "logs": """# Logs Directory

This directory contains execution logs:
- Detailed execution traces
- Error logs
- Performance logs
- Debug information
"""
    }
    return readmes.get(dir_name, f"# {dir_name.title()} Directory\n\nGenerated directory for {dir_name} artifacts.\n")

def initialize_checkpoint_log(instance_dir, project_info, task_description=""):
    """Initialize the comprehensive checkpoint log"""
    checkpoint_log = instance_dir / "CHECKPOINT_LOG.md"

    current_time = datetime.now()
    formatted_time = current_time.strftime('%Y-%m-%d %H:%M:%S')

    log_content = f"""# Checkpoint Log - {formatted_time}

## Project Information
- **Name**: {project_info['name']}
- **Version**: {project_info['version']}
- **Tech Stack**: {project_info['tech_stack']}
- **Instance**: {instance_dir.name}
- **Task**: {task_description}

## Execution Timeline

| Time | Phase | Task | Status | Duration | Risk | Notes |
|------|-------|------|--------|----------|------|-------|
| {current_time.strftime('%H:%M')} | Setup | Initialize | ✅ Complete | - | LOW | Instance created and configured |

## Checkpoint History
- **Checkpoint 0**: {formatted_time} - Initial setup complete

## Phase Progress
- ⏸️ **Investigation**: Pending
- ⏸️ **Flow Analysis**: Pending  
- ⏸️ **Risk Assessment**: Pending
- ⏸️ **Micro Planning**: Pending
- ⏸️ **Implementation**: Pending

## Risk Tracking
- **Active Risk Level**: SETUP
- **Tasks Completed**: 0/TBD
- **Validation Gates Passed**: 0/TBD
- **Rollback Points Created**: 1

## System State
- **Git Commit**: {get_current_git_commit()}
- **Uncommitted Changes**: {"Yes" if get_git_status() else "No"}
- **Working Directory**: {Path.cwd()}

## Rollback Points
- **Point 0**: Initial state (before any changes)
  - Command: `git checkout {get_current_git_commit()}`
  - Files: None modified yet
  - Risk: None

## Notes
- Setup completed successfully
- Ready for investigation phase
- All validation directories created
"""

    with open(checkpoint_log, "w") as f:
        f.write(log_content)

def create_initial_rollback_point(instance_dir):
    """Create the initial rollback point (Point 0)"""
    rollback_dir = instance_dir / "rollback_points"

    # Create Point 0 metadata
    rollback_info = {
        "point_id": 0,
        "timestamp": datetime.now().isoformat(),
        "description": "Initial state before task execution",
        "git_commit": get_current_git_commit(),
        "git_status": get_git_status(),
        "files_modified": [],
        "risk_level": "NONE",
        "restore_commands": [
            f"git checkout {get_current_git_commit()}",
            "# No files to restore - initial state"
        ],
        "validation_notes": "Clean starting state"
    }

    rollback_file = rollback_dir / "point_0.json"
    with open(rollback_file, "w") as f:
        json.dump(rollback_info, f, indent=2)

    # Create emergency rollback script
    emergency_script = rollback_dir / "emergency_rollback.sh"
    script_content = f"""#!/bin/bash
# Emergency rollback to initial state
# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

echo "🚨 EMERGENCY ROLLBACK INITIATED"
echo "Rolling back to initial state..."

# Save current state first
git stash push -m "Emergency rollback stash - $(date)"

# Reset to initial commit
git reset --hard {get_current_git_commit()}

echo "✅ Rollback complete"
echo "Original state restored"
echo "Any uncommitted changes saved in git stash"
"""

    with open(emergency_script, "w") as f:
        f.write(script_content)

    # Make script executable
    emergency_script.chmod(0o755)

def create_instance_metadata(instance_dir, project_info, task_description=""):
    """Create metadata file for the instance"""
    metadata = {
        "instance_id": instance_dir.name,
        "created_at": datetime.now().isoformat(),
        "project_info": project_info,
        "task_description": task_description,
        "initial_git_commit": get_current_git_commit(),
        "initial_git_status": get_git_status(),
        "working_directory": str(Path.cwd()),
        "python_version": sys.version,
        "system_info": {
            "platform": sys.platform,
            "cwd": str(Path.cwd())
        },
        "status": "initialized",
        "phase": "setup",
        "risk_level": "low"
    }

    metadata_file = instance_dir / "instance_metadata.json"
    with open(metadata_file, "w") as f:
        json.dump(metadata, f, indent=2)

def create_quick_access_scripts(instance_dir):
    """Create convenient scripts for common operations"""
    scripts_dir = instance_dir / "scripts"
    scripts_dir.mkdir(exist_ok=True)

    # Status check script
    status_script = scripts_dir / "quick_status.sh"
    with open(status_script, "w") as f:
        f.write(f"""#!/bin/bash
# Quick status check for {instance_dir.name}
echo "=== {instance_dir.name.upper()} STATUS ==="
echo "Instance: {instance_dir.name}"
echo "Created: $(cat {instance_dir}/instance_metadata.json | grep created_at | cut -d'"' -f4)"
echo ""
echo "=== RECENT ACTIVITY ==="
tail -5 {instance_dir}/CHECKPOINT_LOG.md
echo ""
echo "=== GIT STATUS ==="
git status --porcelain
echo ""
echo "=== VALIDATION STATUS ==="
ls -la {instance_dir}/validation/ | grep -E '\\.txt$' | wc -l | xargs echo "Validation files:"
""")
    status_script.chmod(0o755)

    # Rollback helper script
    rollback_script = scripts_dir / "rollback_helper.sh"
    with open(rollback_script, "w") as f:
        f.write(f"""#!/bin/bash
# Rollback helper for {instance_dir.name}
echo "Available rollback points:"
ls {instance_dir}/rollback_points/*.json | while read file; do
    point_id=$(basename "$file" .json | sed 's/point_//')
    desc=$(cat "$file" | grep description | cut -d'"' -f4)
    timestamp=$(cat "$file" | grep timestamp | cut -d'"' -f4)
    echo "  Point $point_id: $desc ($timestamp)"
done
echo ""
echo "To rollback to a point: cat {instance_dir}/rollback_points/point_N.json"
echo "Emergency rollback: {instance_dir}/rollback_points/emergency_rollback.sh"
""")
    rollback_script.chmod(0o755)

def update_checkpoint_log(instance_dir, phase, task_info):
    """Update the checkpoint log with new activity"""
    checkpoint_log = instance_dir / "CHECKPOINT_LOG.md"

    if not checkpoint_log.exists():
        return False

    try:
        # Read existing content
        with open(checkpoint_log, "r") as f:
            content = f.read()

        # Add new entry to timeline table
        current_time = datetime.now().strftime('%H:%M')
        task_name = task_info.get('name', 'Unknown Task')
        task_status = task_info.get('status', '🔄 Started')
        duration = task_info.get('duration', '-')
        risk = task_info.get('risk', 'LOW')
        notes = task_info.get('notes', '')

        new_row = f"| {current_time} | {phase} | {task_name} | {task_status} | {duration} | {risk} | {notes} |"

        # Find the timeline table and insert new row
        lines = content.split('\n')
        table_header_found = False
        insertion_point = -1

        for i, line in enumerate(lines):
            if '| Time | Phase | Task | Status |' in line:
                table_header_found = True
                insertion_point = i + 2  # Skip header and separator
                break

        if table_header_found and insertion_point > 0:
            lines.insert(insertion_point, new_row)

            # Write back the updated content
            with open(checkpoint_log, "w") as f:
                f.write('\n'.join(lines))
            return True

    except Exception as e:
        print(f"Error updating checkpoint log: {e}", file=sys.stderr)
        return False

def find_next_instance_number(storage_dir):
    """Find the next available instance number"""
    instance_num = 1
    while (storage_dir / f"claude-instance-{instance_num}").exists():
        instance_num += 1
    return instance_num

def extract_task_info_from_prompt():
    """Try to extract task information from the current prompt context"""
    # This is a simple heuristic - in a real implementation you might
    # parse the actual prompt or get it from environment variables
    task_description = "Advanced problem-solving task"

    # Try to get from command line args if provided
    if len(sys.argv) > 1:
        task_description = " ".join(sys.argv[1:])

    return {
        "name": "Task Hard Initialization",
        "description": task_description,
        "status": "🔄 Initializing",
        "risk": "SETUP",
        "notes": "Preparing workspace"
    }

def main():
    """Main hook execution with enhanced checkpoint management"""
    try:
        # Parse command line arguments
        parser = argparse.ArgumentParser(description='Enhanced task_hard preparation hook')
        parser.add_argument('--task', help='Task description')
        parser.add_argument('--debug', action='store_true', help='Enable debug mode')
        args, unknown = parser.parse_known_args()

        if args.debug:
            print("Debug mode enabled", file=sys.stderr)

        # Get the current working directory and project info
        project_dir = Path(os.getcwd())
        project_info = get_project_info()

        # Create storage directory
        storage_dir = project_dir / "claude-code-storage"
        storage_dir.mkdir(exist_ok=True)

        # Find next instance number
        instance_num = find_next_instance_number(storage_dir)
        instance_dir = storage_dir / f"claude-instance-{instance_num}"
        instance_dir.mkdir(exist_ok=True)

        if args.debug:
            print(f"Created instance directory: {instance_dir}", file=sys.stderr)

        # Create enhanced directory structure
        create_checkpoint_structure(instance_dir)

        # Extract task information
        task_description = args.task or "Advanced problem-solving with checkpoint management"
        task_info = {
            "name": "Workspace Setup",
            "description": task_description,
            "status": "✅ Complete",
            "risk": "LOW",
            "notes": "Enhanced checkpoint system initialized"
        }

        # Initialize checkpoint log
        initialize_checkpoint_log(instance_dir, project_info, task_description)

        # Create initial rollback point
        create_initial_rollback_point(instance_dir)

        # Create instance metadata
        create_instance_metadata(instance_dir, project_info, task_description)

        # Create quick access scripts
        create_quick_access_scripts(instance_dir)

        # Update checkpoint log with completion
        update_checkpoint_log(instance_dir, "Setup", task_info)

        # Output success message (Claude Code will see this)
        print(f"✅ Enhanced workspace created: {instance_dir.name}")
        print(f"📊 Project: {project_info['name']} ({project_info['tech_stack']})")
        print(f"🎯 Task: {task_description}")
        print(f"🔧 Checkpoint system: Active")
        print(f"📁 Instance directory: {instance_dir}")

        if args.debug:
            print(f"Checkpoint log: {instance_dir}/CHECKPOINT_LOG.md", file=sys.stderr)
            print(f"Emergency rollback: {instance_dir}/rollback_points/emergency_rollback.sh", file=sys.stderr)

        return 0

    except Exception as e:
        print(f"❌ Hook execution failed: {e}", file=sys.stderr)
        if args and args.debug:
            import traceback
            traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())