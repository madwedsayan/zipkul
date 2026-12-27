#!/bin/sh
# Copy only the public website files into dist/ (keeps the brand PDF, original logo files and other repo files private).
set -e
cd "$(dirname "$0")/.."
rm -rf dist
mkdir -p dist/brands
cp index.html services.html government-support.html about.html founder.html contact.html dist/
cp -r css js assets dist/
cp -r brands/web dist/brands/
rm -f dist/assets/world-pins.json
