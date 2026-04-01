#!/bin/bash

# Create archive directory if it doesn't exist
if [ ! -d "archive" ]; then
    mkdir archive
    echo "Created archive directory."
fi

# Generate Timestamp
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")

# Archival Process
if [ -f "grades.csv" ]; then
    ORIGINAL_FILE="grades.csv"
    NEW_NAME="grades_$TIMESTAMP.csv"
    
    mv "$ORIGINAL_FILE" "archive/$NEW_NAME"
    
    touch grades.csv
    
    # Logging
    echo "[$TIMESTAMP] Archived $ORIGINAL_FILE to archive/$NEW_NAME" >> organizer.log
    echo "Archiving complete. Workspace reset."
else
    echo "Error: grades.csv not found to archive."
fi