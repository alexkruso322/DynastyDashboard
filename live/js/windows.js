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
// Which week should be on screen? Sleeper's "week" moves on at midnight Eastern on Monday, sometimes with the last game still going, and it marks the week to look at separately ("display_week").
// So the finished week stays up until Sleeper says to show the next one. The calendar checks both answers: never on to a new week before Tuesday 6 a.m., never stuck on an old one past Thursday 6 a.m.
export function showWeek(st, now = new Date()) {
  const w = +st.week, d = +st.display_week, s = /^(\d{4})-(\d\d)-(\d\d)$/.exec(st.season_start_date || ""); if (!(w > 1)) return w;
  let cal = null, day = 0; if (s) { const t = eastern(new Date(+now - 6 * 3600e3)), a = new Date(Date.UTC(+s[1], +s[2] - 1, +s[3])), n = Math.round((Date.UTC(t.y, t.mo - 1, t.d) - a) / 864e5) + ((a.getUTCDay() + 5) % 7); cal = Math.floor(n / 7) + 1; day = ((n % 7) + 7) % 7; } // weeks run Tuesday to Monday; day 0 is Tuesday
  if (cal === w - 1) return w - 1; if (d === w - 1 && !(cal === w && day >= 2)) return d; return w;
}
export function gameWindow(now = new Date()) {
  const t = eastern(now), y = eastern(new Date(+now - 864e5)); let next = null;
  const on = dayWindows(t).some(([a, b]) => t.min >= a && t.min < b) || dayWindows(y).some(([, b]) => t.min + 1440 < b);
  for (let i = 0; i < 9 && next == null && !on; i++) { const e = eastern(new Date(+now + i * 864e5)); for (const [a] of dayWindows(e)) { const mins = i * 1440 + a - t.min; if (mins > 0 && (next == null || mins < next)) next = mins; } }
  return { active: on, minutesToNext: on ? 0 : next };
}
