const play = document.querySelector('#play-ella');
const screen = document.querySelector('#screen');
const closePlayer = document.querySelector('#close-player');
play.addEventListener('click', event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  if (screen.querySelector('iframe')) return;
  const player = document.createElement('iframe');
  player.title = 'A Message from Ella | Without Consent — Deutsche Telekom';
  player.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture';
  player.allowFullscreen = true;
  player.referrerPolicy = 'origin';
  player.src = 'https://www.youtube-nocookie.com/embed/F4WZ_k0vUDM?autoplay=1&playsinline=1&rel=0';
  play.hidden = true;
  screen.append(player);
  closePlayer.hidden = false;
  const feature = screen.closest('.feature');
  closePlayer.focus({preventScroll: true});
  requestAnimationFrame(() => {
    if (player.isConnected && document.activeElement === closePlayer) {
      feature.scrollIntoView({block: 'start', behavior: 'instant'});
    }
  });
});
closePlayer.addEventListener('click', () => {
  screen.querySelector('iframe')?.remove();
  closePlayer.hidden = true;
  play.hidden = false;
  play.focus();
});
