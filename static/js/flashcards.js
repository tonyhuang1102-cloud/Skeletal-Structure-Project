// Flashcard quiz. Everything runs in the browser, so clicking is instant.
const decks = JSON.parse(document.getElementById("deck-data").textContent);
const $ = id => document.getElementById(id);

let deckName, cards, index, revealed, known, unknown;

function shuffle(list) {
  for (let i = list.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [list[i], list[j]] = [list[j], list[i]];
  }
  return list;
}

function start(cardList) {
  cards = shuffle([...cardList]);
  index = 0;
  revealed = false;
  known = [];
  unknown = [];
  render();
}

function restart() {
  deckName = $("deck-select").value;
  start(Object.keys(decks[deckName]));
}

function answer(knewIt) {
  if (index >= cards.length) return;
  (knewIt ? known : unknown).push(cards[index]);
  index += 1;
  revealed = false;
  render();
}

function flip() {
  if (index >= cards.length) return;
  revealed = !revealed;
  render();
}

function render() {
  $("progress-bar").style.width = `${(index / cards.length) * 100}%`;
  const done = index >= cards.length;
  $("quiz").hidden = done;
  $("finished").hidden = !done;
  if (done) {
    $("known-count").textContent = known.length;
    $("unknown-count").textContent = unknown.length;
    $("review-btn").disabled = unknown.length === 0;
    return;
  }
  const term = cards[index];
  $("counter").textContent = `Card ${index + 1} of ${cards.length}`;
  $("term").textContent = term;
  $("definition").textContent = decks[deckName][term];
  $("definition").hidden = !revealed;
  $("card").classList.toggle("revealed", revealed);
}

$("deck-select").addEventListener("change", restart);
$("card").addEventListener("click", flip);
$("right-btn").addEventListener("click", () => answer(true));
$("unsure-btn").addEventListener("click", () => answer(false));
$("restart-btn").addEventListener("click", restart);
$("review-btn").addEventListener("click", () => start(unknown));

document.addEventListener("keydown", event => {
  if (["INPUT", "SELECT", "TEXTAREA"].includes(event.target.tagName)) return;
  if (event.key === " ") {
    // A focused button already reacts to Space by itself.
    if (event.target.tagName === "BUTTON") return;
    event.preventDefault();
    flip();
  }
  else if (event.key === "ArrowRight") answer(true);
  else if (event.key === "ArrowLeft") answer(false);
});

restart();
