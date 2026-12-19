document.addEventListener("DOMContentLoaded", function () {
  var el = document.querySelector(".typed");
  var lines = [
    "data and analytics, cosmetics",
    "vaud, switzerland",
    "kedge, cbs",
    "french, english, spanish, portuguese"
  ];
  var cursor = document.createElement("span");
  cursor.className = "typed-cursor";
  cursor.setAttribute("aria-hidden", "true");
  cursor.textContent = "|";
  el.after(cursor);

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    lines.forEach(function (line, index) {
      if (index) el.appendChild(document.createElement("br"));
      el.appendChild(document.createTextNode(line));
    });
  } else {
    var text = lines.join("\n");
    var i = 0;
    var typeNext = function () {
      if (i >= text.length) return;
      var ch = text.charAt(i);
      i += 1;
      if (ch === "\n") el.appendChild(document.createElement("br"));
      else el.appendChild(document.createTextNode(ch));
      setTimeout(typeNext, ch === "\n" ? 80 : 16);
    };
    setTimeout(typeNext, 220);
  }

  var glyphs = document.querySelectorAll(".glyph");
  window.addEventListener("pointermove", function (event) {
    glyphs.forEach(function (el) {
      var rect = el.getBoundingClientRect();
      var dx = rect.left + rect.width / 2 - event.clientX;
      var dy = rect.top + rect.height / 2 - event.clientY;
      var dist = Math.hypot(dx, dy) || 1;
      var reach = 180;
      if (dist < reach) {
        var force = (reach - dist) / reach;
        var push = force * 22;
        el.style.translate = (dx / dist) * push + "px " + (dy / dist) * push + "px";
        el.style.rotate = (dx > 0 ? 1 : -1) * force * 16 + "deg";
        if (!el.classList.contains("is-on")) el.style.opacity = String(0.45 + force * 0.55);
      } else {
        el.style.translate = "";
        el.style.rotate = "";
        if (!el.classList.contains("is-on")) el.style.opacity = "";
      }
    });
  }, { passive: true });
});

document.addEventListener("click", function (event) {
  var glyph = event.target.closest(".glyph");
  if (glyph) {
    glyph.classList.toggle("is-on");
    if (glyph.classList.contains("is-on")) glyph.style.opacity = "";
    return;
  }
  var hit = event.target.closest(".project-hit");
  var close = event.target.closest(".project-close");
  if (!hit && !close) return;
  var card = event.target.closest(".project-card");
  var open = close ? false : !card.classList.contains("is-open");
  card.classList.toggle("is-open", open);
  card.querySelector(".project-hit").setAttribute("aria-expanded", open ? "true" : "false");
});
