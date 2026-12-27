// Bound Google Sheets script. Read only. Returns aggregate first-column key statistics.
function auditKeys() {
  const tab = SpreadsheetApp.getActiveSheet();
  const count = Math.max(0, tab.getLastRow()-1);
  if (count > 100000) throw Error('Partition the sheet first');
  const keys = count ? tab.getRange(2,1,count,1).getDisplayValues().flat() : [];
  const present = keys.filter(key => key.trim());
  return {rows:count, blank:count-present.length, duplicates:present.length-new Set(present).size};
}
