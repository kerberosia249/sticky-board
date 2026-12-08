# Sticky Board

가벼운 개인용 스티키 노트 / 할 일 보드. Mac 앱(Tauri)과 Android 웹앱(PWA), Supabase 동기화.

- `web/` 앱 화면 (Android 웹앱으로도 배포)
- `src-tauri/` Mac 앱 포장
- `supabase.sql` 동기화용 테이블
- main에 올리면 GitHub Actions가 Mac 앱(.dmg)을 Release로 만들고 웹앱을 GitHub Pages에 배포
