#!/bin/sh
# Copy only the public website files into dist/ (keeps the brand PDF and other repo files private).
set -e
cd "$(dirname "$0")/.."
rm -rf dist
mkdir -p dist
cp index.html services.html government-support.html about.html contact.html dist/
cp -r css js assets dist/
