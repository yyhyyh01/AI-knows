// No dependencies; runs in Node.js or any modern JS runtime.
function run(name, strategy) {
  let balance = name === "insufficient" ? 29 : 120;
  let viewRevision = 0, offerRevision = 1, eligible = balance >= 30;
  const consumed = new Set();
  const capture = (id) => ({ id, viewRevision, offerRevision });
  const receive = (event) => {
    if ((strategy === "render-revision" && event.viewRevision !== viewRevision)
        || event.offerRevision !== offerRevision || consumed.has(event.id)
        || !eligible || balance < 30) return false;
    consumed.add(event.id);
    balance -= 30;
    return true;
  };
  const pending = capture("click-1");
  if (name === "passive-display-update") { balance += 2; viewRevision += 1; }
  if (name === "genuine-offer-change") { offerRevision += 1; viewRevision += 1; }
  if (name === "becomes-unaffordable") { balance = 29; eligible = false; viewRevision += 1; }
  let accepted = Number(receive(pending));
  if (name === "duplicate-delivery") accepted += Number(receive(pending));
  return { accepted, balance };
}
const expectations = [
  ["passive-display-update", [0,122], [1,92]],
  ["genuine-offer-change", [0,120], [0,120]],
  ["duplicate-delivery", [1,90], [1,90]],
  ["insufficient", [0,29], [0,29]],
  ["becomes-unaffordable", [0,29], [0,29]]
];
const rows = expectations.map(([name, baselineExpected, correctedExpected]) => {
  const baseline = run(name,"render-revision");
  const corrected = run(name,"action-revision");
  for (const [got, expected] of [[baseline,baselineExpected],[corrected,correctedExpected]])
    if (got.accepted !== expected[0] || got.balance !== expected[1])
      throw new Error(name + ": wrong accepted count or balance");
  return { name, baseline, corrected };
});
console.log(JSON.stringify(rows,null,2));
