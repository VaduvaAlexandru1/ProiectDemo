/**
 * Vâlcea 65+ · landing tablete
 * Interacțiuni demo din prima secțiune: comutare tablete + check-in „Sunt bine”.
 */
(function () {
  'use strict';

  const tabs = Array.from(document.querySelectorAll('.stage-tab'));
  const views = {
    senior: document.getElementById('view-senior'),
    team: document.getElementById('view-team')
  };
  const buttonGroups = Array.from(document.querySelectorAll('.tablet-buttons'));
  const stageNote = document.getElementById('stageNote');

  function setView(view) {
    tabs.forEach((tab) => {
      const active = tab.dataset.view === view;
      tab.classList.toggle('active', active);
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
    });
    Object.keys(views).forEach((key) => {
      const panel = views[key];
      if (!panel) return;
      const active = key === view;
      panel.hidden = !active;
      panel.classList.toggle('active', active);
    });
    buttonGroups.forEach((group) => {
      group.hidden = group.dataset.for !== view;
    });
    if (stageNote) {
      stageNote.textContent = view === 'senior'
        ? 'Demo interactiv · apasă „Sunt bine”'
        : 'Demo interactiv · comută tableta din stânga';
    }
  }

  tabs.forEach((tab) => {
    tab.addEventListener('click', () => setView(tab.dataset.view));
  });

  // navigare cu tastatură între taburi
  const tablist = document.querySelector('.stage-tabs');
  if (tablist) {
    tablist.addEventListener('keydown', (event) => {
      if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return;
      const currentIndex = tabs.findIndex((tab) => tab.classList.contains('active'));
      if (currentIndex < 0) return;
      const nextIndex = (currentIndex + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
      const next = tabs[nextIndex];
      setView(next.dataset.view);
      next.focus();
      event.preventDefault();
    });
  }

  // Check-in „Sunt bine”
  const checkinPanel = document.getElementById('checkinPanel');
  const checkinBtn = document.getElementById('checkinBtn');
  const hwOk = document.getElementById('hwOk');
  const checkinTitle = document.getElementById('checkinTitle');
  const checkinText = document.getElementById('checkinText');
  const checkinStatus = document.getElementById('checkinStatus');
  let checkedIn = false;

  function doCheckin() {
    setView('senior');
    if (checkedIn || !checkinPanel) return;
    checkedIn = true;
    checkinPanel.classList.add('is-done');
    if (checkinTitle) checkinTitle.textContent = 'Trimis';
    if (checkinText) checkinText.textContent = '08:42 · confirmat';
    if (checkinStatus) checkinStatus.textContent = 'Check-in trimis la 08:42 · fiica și asistenta au fost anunțate.';
    if (hwOk) {
      hwOk.classList.add('is-done');
      hwOk.setAttribute('aria-pressed', 'true');
    }
  }

  if (checkinBtn) checkinBtn.addEventListener('click', doCheckin);
  if (hwOk) hwOk.addEventListener('click', doCheckin);

  // Stare inițială
  setView('senior');
})();
