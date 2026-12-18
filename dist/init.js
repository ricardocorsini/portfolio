// Set the selected theme before the stylesheet is loaded.
try {
  if (localStorage.getItem('rc-theme') === 'light') {
    document.documentElement.dataset.theme = 'light';
    document.querySelector('meta[name="theme-color"]').content = '#fcfcfd';
  }
} catch { /* The default theme also works without browser storage. */ }
