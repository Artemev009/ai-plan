/**
 * Google Apps Script — Webhook для дублирования текстов и PNG/видео
 * из контент-плана Twiglles AI (GitHub Pages) на Google Диск.
 *
 * Как запустить за 2 минуты:
 * 1. Откройте https://script.google.com → Новый проект.
 * 2. Вставьте весь этот код в Code.gs и нажмите Ctrl+S.
 * 3. Нажмите «Начать развертывание» (Deploy) → «Новое развертывание» → «Веб-приложение».
 * 4. Запуск от имени: «От моего имени» (Me).
 *    У кого есть доступ: «Все» (Anyone).
 * 5. Подтвердите доступ к Google Диску и скопируйте выданный URL (заканчивается на /exec).
 * 6. Вставьте URL в кнопку «Диск: подключить» в шапке контент-плана.
 */

function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var rootName = data.rootFolder || 'Twiglles_AI_Content_Plan';
    var root = getOrCreateFolder_(DriveApp.getRootFolder(), rootName);
    var weekDir = getOrCreateFolder_(root, sanitize_(data.weekLabel || 'Week'));
    var postDir = getOrCreateFolder_(
      weekDir,
      sanitize_((data.code || 'POST') + '_' + (data.title || '').slice(0, 42))
    );

    var textBody = [
      'ПОСТ: ' + (data.code || '') + ' (' + (data.format || '') + ' · ' + (data.priority || '') + ')',
      'ТЕМА: ' + (data.title || ''),
      'ДЕДЛАЙН ГЛАВРЕДУ: ' + (data.editorDeadline || ''),
      'ДЕДЛАЙН АВТОРУ: ' + (data.authorDeadline || ''),
      'ДАТА ВЫХОДА: ' + (data.publishDate || ''),
      '',
      '--- СМЫСЛ / БРИФ ---',
      data.idea || '',
      '',
      '--- ТЕКСТ АВТОРА ---',
      data.authorText || '(пока не заполнен)',
      '',
      '--- РЕЗЕРВ ГЛАВРЕДА ---',
      data.fallbackText || ''
    ].join('\n');

    upsertFile_(
      postDir,
      'post_text.txt',
      Utilities.newBlob(textBody, 'text/plain; charset=utf-8', 'post_text.txt')
    );

    var files = data.files || [];
    for (var i = 0; i < files.length; i++) {
      var f = files[i];
      if (!f.base64) continue;
      var bytes = Utilities.base64Decode(f.base64);
      var blob = Utilities.newBlob(
        bytes,
        f.mimeType || 'application/octet-stream',
        f.name || ('file_' + (i + 1))
      );
      upsertFile_(postDir, blob.getName(), blob);
    }

    return ContentService
      .createTextOutput(JSON.stringify({
        ok: true,
        folderUrl: postDir.getUrl(),
        filesSaved: files.length + 1
      }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}

function getOrCreateFolder_(parent, name) {
  var it = parent.getFoldersByName(name);
  return it.hasNext() ? it.next() : parent.createFolder(name);
}

function upsertFile_(folder, name, blob) {
  var it = folder.getFilesByName(name);
  while (it.hasNext()) {
    it.next().setTrashed(true);
  }
  return folder.createFile(blob);
}

function sanitize_(s) {
  return String(s).replace(/[\\/:*?"<>|]/g, '_').trim();
}
