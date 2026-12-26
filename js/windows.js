// When are NFL games usually on? Times are Eastern. This only decides how often to ask for scores.
// A score that changes outside these hours also switches the page to fast updates (see engine.js).
const H = (h, m = 0) => h * 60 + m;
export function eastern(date) {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", weekday: "short", hour: "numeric", minute: "numeric" }).formatToParts(date).map((x) => [x.type, x.value]));
  return { y: +p.year, mo: +p.month, d: +p.day, wd: p.weekday, min: +p.hour * 60 + +p.minute };
}
function dayWindows({ mo, d, wd }) { // [start, end] in minutes after midnight; the end may run past midnight
  if (mo > 2 && mo < 8) return [];
  const w = []; const late = H(24, 45);
  if (wd === "Sun") w.push([H(9, 25), late]);
  if (wd === "Mon") w.push([H(18, 55), late]);
  if (wd === "Thu") w.push(mo === 11 && d >= 22 && d <= 28 ? [H(12, 25), late] : [H(20, 10), late]);
  if (wd === "Fri" && mo === 11 && d >= 23 && d <= 29) w.push([H(14, 55), H(19)]);
  if (wd === "Sat" && ((mo === 12 && d >= 14) || mo === 1)) w.push([H(12, 55), late]);
  if (mo === 12 && d === 25 && !w.length) w.push([H(12, 55), late]);
  return w;
}
export function gameWindow(now = new Date()) {
  const t = eastern(now), y = eastern(new Date(+now - 864e5)); let next = null;
  const on = dayWindows(t).some(([a, b]) => t.min >= a && t.min < b) || dayWindows(y).some(([, b]) => t.min + 1440 < b);
  for (let i = 0; i < 9 && next == null && !on; i++) { const e = eastern(new Date(+now + i * 864e5)); for (const [a] of dayWindows(e)) { const mins = i * 1440 + a - t.min; if (mins > 0 && (next == null || mins < next)) next = mins; } }
  return { active: on, minutesToNext: on ? 0 : next };
}
