"""Small inlined symbols, with their accessible names provided by the link or button."""
SYMBOLS = {
    'pin': '<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/>',
    'download': '<path d="M12 3v12m-5-5 5 5 5-5M3 15v4a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-4"/>',
    'diagonal': '<path d="m5 5 13 13M6 18h12V6"/>',
    'down': '<path d="M12 3v18m-8-8 8 8 8-8"/>',
    'sun': '<circle cx="12" cy="12" r="4.4"/><path d="M12 1v3m0 16v3M1 12h3m16 0h3M4.2 4.2 6.3 6.3m11.4 11.4 2.1 2.1M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
    'moon': '<path d="M21 13.1A9.3 9.3 0 0 1 10.9 3 9.35 9.35 0 1 0 21 13.1Z"/>',
    'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
    'close': '<path d="m5 5 14 14M5 19 19 5"/>',
    'github': '<path fill="currentColor" stroke="none" d="M12 .6a11.5 11.5 0 0 0-3.63 22.42c.58.11.78-.24.78-.56v-2.1c-3.2.7-3.87-1.37-3.87-1.37-.53-1.36-1.29-1.69-1.29-1.69-1.04-.71.08-.7.08-.7 1.15.09 1.76 1.19 1.76 1.19 1.04 1.75 2.7 1.24 3.37.95.1-.73.41-1.23.73-1.51-2.55-.28-5.24-1.29-5.24-5.68 0-1.24.44-2.27 1.18-3.08-.12-.28-.51-1.43.12-3.05 0 0 .97-.3 3.17 1.18a11.5 11.5 0 0 1 5.76 0C17.1 5.11 18.08 5.42 18.08 5.42c.62 1.62.23 2.77.12 3.06a4.45 4.45 0 0 1 1.17 3.07c0 4.4-2.69 5.39-5.25 5.68.41.35.78 1.05.78 2.13v3.14c0 .31.2.66.78.54A11.5 11.5 0 0 0 12 .6Z"/>',
    'linkedin': '<rect x="2.3" y="2.3" width="19.4" height="19.4" rx="3"/><circle fill="currentColor" stroke="none" cx="7.35" cy="7.1" r="1.4"/><path stroke-width="2.3" d="M7.35 11v6.5M11.65 11v6.5m0-3.8c0-4.1 5.9-4.6 5.9-.2v4"/>',
    'lattes': '<path d="M1 9 12 4l11 5-11 5L1 9Zm4.4 2.4v5.9a12 12 0 0 0 13.2 0v-5.9M22 9.6V16"/>',
    'mail': '<rect x="2" y="4.2" width="20" height="15.6" rx="2.3"/><path d="m3 6 9 6.5L21 6"/>',
    'whatsapp': '<path d="m4.1 17.1-1.3 4.6 4.9-1.4a9.55 9.55 0 1 0-3.6-3.2Z"/><path stroke="none" fill="currentColor" d="M8 7.8C5.3 10.2 13.4 19 16.5 16l.6-1.3-3.1-1.6-1.1 1c-1.4-.6-2.8-2.1-3.2-3.2l1.1-1L9.4 7H8.5Z"/>',
    'expand': '<path d="M4 10V4h6m4 0h6v6m0 4v6h-6m-4 0H4v-6"/>',
}
def icon(name):
    return (f'<svg class="icon {name}" aria-hidden="true" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
            + SYMBOLS[name] + '</svg>')
