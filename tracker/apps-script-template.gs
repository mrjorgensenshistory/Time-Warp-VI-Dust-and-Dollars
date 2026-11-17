/**
 * ACE Game Tracker — reference template for Time Warp VI: Dust and Dollars.
 *
 * YOU DO NOT NEED TO DEPLOY THIS. The game already posts to the live "ACE Game Tracker" web app
 * (the same URL Time Warp V uses, set in tools/build.py as TRACKER_URL). That deployment files rows
 * by the `game` field and created the sheet "Tracker — Time Warp VI Dust and Dollars (25-26)" on its own.
 *
 * This file documents the payload the game sends and is a drop-in doPost if the tracker ever has to be
 * rebuilt from scratch. If you ever edit the LIVE script, redeploy with
 *   Deploy -> Manage deployments -> (pencil) -> Version: New version -> Deploy.
 * "New deployment" mints a NEW URL and silently orphans every game already pointing at the old one.
 *
 * Payload (JSON, sent as text/plain by navigator.sendBeacon just before the review screen):
 * {
 *   timestamp: "2026-12-02T18:04:11.000Z",
 *   game:      "Time Warp VI Dust and Dollars",
 *   period:    "Period 4",            // dropdown is P4 / P5 / P6 only
 *   firstName: "...", lastName: "...", studentId: "...",
 *   status:    "character_complete",  // counted in the Completions column
 *   score:     "12/14",               // first-try points over the route maximum
 *   restarts:  1,                     // game-overs on this play
 *   timeSpent: 742,                   // seconds since clock-in
 *   path:      "Caroline Henderson"   // route name
 * }
 */

var HEADERS = ['Period', 'Student ID', 'First Name', 'Last Name', 'Status', 'Completions', 'Attempts', 'Restarts', 'Time', 'Score', 'Character/Path', 'Last Played'];

function doGet() {
  return ContentService.createTextOutput('ACE Game Tracker — running.');
}

function doPost(e) {
  var p = JSON.parse(e.postData.contents || '{}');
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var name = (p.game || 'Untitled Game').toString().slice(0, 90);
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(HEADERS);
    sh.setFrozenRows(1);
  }
  var period = String(p.period || '').replace(/^Period\s*/i, '');
  var mins = Math.floor((p.timeSpent || 0) / 60), secs = (p.timeSpent || 0) % 60;
  var time = mins + ':' + (secs < 10 ? '0' : '') + secs;
  var completions = p.status === 'character_complete' ? 1 : 0;

  // One row per student per game; the Character/Path column accumulates routes.
  var data = sh.getDataRange().getValues();
  for (var r = 1; r < data.length; r++) {
    if (String(data[r][1]) === String(p.studentId || '') && String(data[r][0]) === period && p.studentId) {
      var paths = String(data[r][10] || '');
      if (paths.indexOf(p.path) < 0) paths = paths ? paths + ', ' + p.path : p.path;
      sh.getRange(r + 1, 1, 1, HEADERS.length).setValues([[period, p.studentId, p.firstName, p.lastName, p.status,
        (Number(data[r][5]) || 0) + completions, (Number(data[r][6]) || 0) + 1, (Number(data[r][7]) || 0) + (p.restarts || 0),
        time, p.score || '', paths, p.timestamp || new Date().toISOString()]]);
      return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
    }
  }
  sh.appendRow([period, p.studentId || '', p.firstName || '', p.lastName || '', p.status || '', completions, 1, p.restarts || 0,
    time, p.score || '', p.path || '', p.timestamp || new Date().toISOString()]);
  return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
}
