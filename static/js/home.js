$(function() {
  /* NOTE: hard-refresh the browser once you've updated this */
  $(".typed").typed({
    strings: [
      "<br/>" +
      "' work: data and analytics, cosmetics<br/> ^100" +
      "' place: vaud, switzerland<br/> ^100" +
      "' education: kedge, cbs<br/> ^100" +
      "' languages: french, english<br/> ^80" +
      "' spanish, portuguese<br/> ^100"
    ],
    showCursor: true,
    cursorChar: '_',
    autoInsertCss: true,
    typeSpeed: 0.001,
    startDelay: 50,
    loop: false,
    showCursor: false,
    onStart: $('.message form').hide(),
    onStop: $('.message form').show(),
    onTypingResumed: $('.message form').hide(),
    onTypingPaused: $('.message form').show(),
    onComplete: $('.message form').show(),
    onStringTyped: function(pos, self) {$('.message form').show();},
  });
  $('.message form').hide()
});

document.addEventListener("click", function (event) {
  var hit = event.target.closest(".project-hit");
  var close = event.target.closest(".project-close");
  if (!hit && !close) return;
  var card = event.target.closest(".project-card");
  var open = !card.classList.contains("is-open");
  if (close) open = false;
  card.classList.toggle("is-open", open);
  card.querySelector(".project-hit").setAttribute("aria-expanded", open ? "true" : "false");
});

