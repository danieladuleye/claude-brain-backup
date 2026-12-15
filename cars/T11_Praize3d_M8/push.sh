#!/bin/bash
# push.sh "message"  -> commit cars/T11_Praize3d_M8 and push
cd C:/Users/Eriol/claude-brain-backup || exit 1
git add cars/T11_Praize3d_M8
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git -c http.sslBackend=openssl push -q origin HEAD
git log --oneline -1
