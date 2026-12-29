#!/usr/bin/env bash
PROJECT_NAME="$1"
if [ -z "$PROJECT_NAME" ]; then
 echo "Usage: bash init_workspace.sh <project_name>"
exit 1
fi

echo "Initializing VLSI workspace: $PROJECT_NAME"

mkdir -p "$PROJECT_NAME"/{rtl,sim,logs,reports,work}

cat << EOF > "$PROJECT_NAME/cds.lib"
-- Cadence Virtuoso Library Definition File
DEFINE $PROJECT_NAME ./work
EOF

echo "Checking required tools..."
for tool in python3 tclsh git virtuoso; do
   if command -v "$tool" &> /dev/null; then
      echo "  [OK]      $tool found"
   else
      echo "  [MISSING] $tool not found in PATH"
   fi
done

echo "Workspace created successfully: $PROJECT_NAME"
