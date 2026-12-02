;(function () {
  if (typeof window.matchMedia !== 'function') {
    return
  }

  var links = Array.prototype.slice.call(
    document.head.querySelectorAll('link[rel*="icon"][media]')
  )
  if (!links.length) {
    return
  }

  var current = document.createElement('link')
  current.setAttribute('rel', 'icon')
  document.head.appendChild(current)

  function syncFavicon() {
    for (var i = 0; i < links.length; i++) {
      if (window.matchMedia(links[i].media).matches) {
        current.setAttribute('type', links[i].getAttribute('type') || 'image/svg+xml')
        current.setAttribute('href', links[i].getAttribute('href'))
        break
      }
    }
  }

  syncFavicon()
  var darkQuery = window.matchMedia('(prefers-color-scheme: dark)')
  if (typeof darkQuery.addEventListener === 'function') {
    darkQuery.addEventListener('change', syncFavicon)
  } else if (typeof darkQuery.addListener === 'function') {
    darkQuery.addListener(syncFavicon)
  }
})()