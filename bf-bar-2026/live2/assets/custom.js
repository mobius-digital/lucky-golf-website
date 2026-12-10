// Swap <br> for a space in Checkout+ Loop snippet
document.addEventListener('DOMContentLoaded', () => {
  const swapChar = () => {
    document.querySelectorAll('.loop-return-coverage__title br').forEach(br => {
      br.replaceWith(document.createTextNode(' '));
    });
  };

  swapChar();

  const domObserver = new MutationObserver(() => swapChar());

  domObserver.observe(document.body, { 
    childList: true, 
    subtree: true 
  });
});