document.addEventListener("DOMContentLoaded", function () {
  var el = document.querySelector(".typed");
  var text = "Here is my vitrine compiling the projects I have been working on. See the cards below for more details";
  var cursor = document.createElement("span");
  cursor.className = "typed-cursor";
  cursor.setAttribute("aria-hidden", "true");
  cursor.textContent = "|";
  el.after(cursor);

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    el.textContent = text;
    return;
  }

  var i = 0;
  var typeNext = function () {
    if (i >= text.length) return;
    el.appendChild(document.createTextNode(text.charAt(i)));
    i += 1;
    setTimeout(typeNext, 16);
  };
  setTimeout(typeNext, 180);
});

document.addEventListener("click", function (event) {
  var hit = event.target.closest(".project-hit");
  var close = event.target.closest(".project-close");
  if (!hit && !close) return;
  var card = event.target.closest(".project-card");
  var open = close ? false : !card.classList.contains("is-open");
  card.classList.toggle("is-open", open);
  card.querySelector(".project-hit").setAttribute("aria-expanded", open ? "true" : "false");
});
