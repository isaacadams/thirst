// Runs the game (thirst.wasm, built from web.blood) in this page: sends it keys and the time,
// shows its picture, and keeps its save in localStorage.

const DREW = 1, SAVE = 2, ERASE = 4, QUIT = 8, BROKEN = 16
const PRESS = 1, REPEAT = 2, RELEASE = 3
const slot = document.getElementById('slot')
const query = new URLSearchParams(location.search)
const choice = query.get('demo') || query.get('slot') || '1'
slot.value = Array.from(slot.options).some(o => o.value === choice) ? choice : '1'
const selected = slot.value
const sample = ['village','classes','vesper','motion'].indexOf(selected) + 1
const GAME = selected === '1' ? 'thirst.save' : 'thirst.save.' + selected
const SETTINGS = 'thirst.settings'
const backup = GAME + '.previous'
const recover = document.getElementById('recover')
const status = document.getElementById('status')
let lastRead = '', pending = '', blocked = false

function report(text, error = false) {
  status.textContent = text
  status.classList.toggle('error', error)
}
const KEYS = {
  ArrowLeft: 57350, ArrowRight: 57351, ArrowUp: 57352, ArrowDown: 57353,
  Enter: 13, Escape: 27, Tab: 9,
}
// The game needs 70 by 22 letters, each 8 by 16 pixels.
const MIN_COLS = 70, MIN_ROWS = 22, MAX_COLS = 240, MAX_ROWS = 90

const stage = document.getElementById('stage')
const canvas = document.getElementById('screen')
const message = document.getElementById('message')
const ctx = canvas.getContext('2d', { alpha: false })

let game, page
let cols = 0, rows = 0, picture = 0, pictureSize = 0
let stopped = false

// Only replace a slot if it still holds what this tab last read.
const store = {
  get(key) {
    try { return localStorage.getItem(key) ?? '' }
    catch { blocked = true; report('Storage unavailable. Export before closing.', true); return '' }
  },
  set(key, value) {
    try { localStorage.setItem(key, value); return localStorage.getItem(key) === value }
    catch { return false }
  },
}

function writeSave(text) {
  if (sample) return
  pending = text
  if (blocked) return
  const current = store.get(GAME)
  if (blocked) return
  if (current !== lastRead) {
    blocked = true
    report('Slot changed in another tab. Export this run.', true)
    return
  }
  if (current === text) { pending = ''; return }
  if (current && !store.set(backup, current)) {
    report('Backup failed. Old save kept. Export this run.', true)
    return
  }
  recover.hidden = !current && !store.get(backup)
  if (!store.set(GAME, text)) {
    report('Save failed. Export before closing.', true)
    return
  }
  lastRead = text
  pending = ''
  report('Saved in this browser')
}

function download(text, name) {
  if (!text) return report('No save to export yet.', true)
  const link = document.createElement('a')
  link.href = URL.createObjectURL(new Blob([text], {type:'application/json'}))
  link.download = 'thirst-' + name + '.json'
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 1000)
}

function changeSlot(next) {
  const url = new URL(location.href)
  url.search = Number(next) ? '?slot=' + next : '?demo=' + next
  location.assign(url)
}

function saveControls() {
  slot.onchange = () => {
    const next = slot.value
    slot.value = selected
    if (!sample && !stopped) keep(true)
    if (pending && !confirm('Unsaved progress will be lost. Switch anyway?')) return
    changeSlot(next)
  }
  if (sample) {
    report('Practice only · progress resets on reload')
    for (const id of ['export','import']) document.getElementById(id).hidden = true
    return
  }
  recover.hidden = !store.get(backup)
  recover.onclick = () => download(store.get(backup), selected + '-backup')
  document.getElementById('export').onclick = () => {
    if (!stopped) keep(true)
    download(pending || lastRead, selected)
    canvas.focus()
  }
  const input = document.getElementById('file')
  document.getElementById('import').onclick = () => input.click()
  input.onchange = async () => {
    const file = input.files[0]
    input.value = ''
    if (!file) return
    if (file.size > 4 * 1024 * 1024) return report('Save file too large.', true)
    try {
      const text = await file.text()
      const bytes = new TextEncoder().encode(text)
      const ptr = game.blood_alloc(bytes.length || 1, 16) >>> 0
      if (!ptr) throw Error()
      try {
        new Uint8Array(game.memory.buffer, ptr, bytes.length).set(bytes)
        if (!game.web_valid(ptr, bytes.length)) return report('Invalid or incompatible save.', true)
      } finally { game.blood_free(ptr, bytes.length || 1) }
      if (!stopped) keep(true)
      if (pending || blocked) return report('Export this run before switching slots.', true)
      const target = ['1','2','3'].find(i => !store.get(i === '1' ? 'thirst.save' : 'thirst.save.' + i))
      if (!target || blocked) return report('Import needs an empty slot.', true)
      const key = target === '1' ? 'thirst.save' : 'thirst.save.' + target
      if (!store.set(key, text)) throw Error()
      stopped = true
      if (target === selected) location.reload()
      else changeSlot(target)
    } catch { report('Import failed. Check your file and storage.', true) }
  }
}

const nanoseconds = () => BigInt(Math.round(performance.now() * 1e6))

function open() {
  lastRead = sample ? '' : store.get(GAME)
  const save = new TextEncoder().encode(lastRead)
  const [fps, view] = store.get(SETTINGS).split(' ')
  let at = 0
  if (save.length) {
    at = game.blood_alloc(save.length, 16) >>> 0
    new Uint8Array(game.memory.buffer, at, save.length).set(save)
  }
  page = game.web_open(nanoseconds(), BigInt(Date.now()), Number(fps) || 60, view !== 'close', at, save.length)
  if (at) game.blood_free(at, save.length)
  if (sample) game.web_sample(page, sample)
  else if (!blocked) report(lastRead ? 'Continue available' : 'New campaign')
}

function keep(leaving) {
  if (sample) return
  for (let room = 1 << 18; ;) {
    const at = game.blood_alloc(room, 16) >>> 0
    if (!at) return
    const length = game.web_save(page, leaving, at, room) >>> 0
    const text = length && length <= room ? new TextDecoder().decode(new Uint8Array(game.memory.buffer, at, length)) : ''
    game.blood_free(at, room)
    if (text) writeSave(text)
    if (length <= room) return
    room = length
  }
}

function keepSettings() {
  const packed = game.web_settings(page)
  store.set(SETTINGS, `${packed & 255} ${packed & 256 ? 'far' : 'close'}`)
}

// Fills the stage with whole letters, at a whole number of screen pixels each if they stay readable.
function fit() {
  const dpr = window.devicePixelRatio || 1
  const w = stage.clientWidth * dpr, h = stage.clientHeight * dpr
  if (!w || !h) return
  let scale = Math.floor(Math.min(w / (8 * 84), h / (16 * 26)))
  if (scale * 16 / dpr < 12) scale = Math.min(w / (8 * MIN_COLS), h / (16 * MIN_ROWS))
  const clamp = (n, low, high) => Math.max(low, Math.min(high, Math.floor(n + 1e-6)))
  const c = clamp(w / (8 * scale), MIN_COLS, MAX_COLS), r = clamp(h / (16 * scale), MIN_ROWS, MAX_ROWS)
  canvas.style.width = `${c * 8 * scale / dpr}px`
  canvas.style.height = `${r * 16 * scale / dpr}px`
  if (c === cols && r === rows) return
  if (picture) game.blood_free(picture, pictureSize)
  cols = c
  rows = r
  pictureSize = cols * 8 * rows * 16 * 4
  picture = game.blood_alloc(pictureSize, 16) >>> 0
  if (!picture) throw Error('out of memory')
  canvas.width = cols * 8
  canvas.height = rows * 16
}

function frame() {
  if (stopped) return
  requestAnimationFrame(frame)
  guard(() => {
    const said = game.web_frame(page, nanoseconds(), BigInt(Math.floor(Date.now() / 1000)), cols, rows, picture, pictureSize / 4)
    if (said & BROKEN) {
      blocked = true
      report('Unreadable save kept. Export it or choose another slot.', true)
    }
    if ((said & ERASE) && !sample && store.get(GAME) === lastRead && !blocked) {
      try {
        localStorage.removeItem(backup)
        localStorage.removeItem(GAME)
        pending = lastRead = ''
        recover.hidden = true
        report('Campaign ended')
      } catch { report('Could not remove the expired save.', true) }
    }
    if (said & SAVE) keep(false)
    if (said & DREW) {
      const pixels = new Uint8ClampedArray(game.memory.buffer, picture, pictureSize)
      ctx.putImageData(new ImageData(pixels, canvas.width, canvas.height), 0, 0)
    }
  })
}

function key(code, kind) {
  if (stopped || !page) return
  guard(() => {
    const said = game.web_key(page, code, kind)
    if (kind === PRESS) keepSettings()
    if (said & QUIT) {
      keep(true)
      if (pending) return
      game.web_close(page)
      open()
    }
  })
}

// A crash leaves the last save alone, so reloading picks up from there.
function guard(run) {
  try { run() } catch (error) {
    stopped = true
    console.error(error)
    fail('The game crashed. Reload the page to carry on from your last save.')
  }
}

function fail(text) {
  message.textContent = text
  message.hidden = false
  canvas.hidden = true
}

function codeOf(event) {
  if (event.ctrlKey || event.metaKey || event.altKey) return 0
  if (KEYS[event.key]) return KEYS[event.key]
  const letter = event.key.toLowerCase()
  return /^[a-z0-9 ]$/.test(letter) ? letter.charCodeAt(0) : 0
}

function listen() {
  // Which code each key sent, so letting go of Shift first can't leave you walking.
  const down = new Map()
  addEventListener('keydown', event => {
    if (event.target instanceof Element && event.target.closest('footer')) return
    if (event.target instanceof HTMLAnchorElement && (event.key === 'Enter' || event.key === 'Tab')) return
    const code = codeOf(event)
    if (!code) return
    event.preventDefault()
    down.set(event.code, code)
    key(code, event.repeat ? REPEAT : PRESS)
  })
  addEventListener('keyup', event => {
    const code = down.get(event.code)
    down.delete(event.code)
    if (code) key(code, RELEASE)
  })
  for (const button of document.querySelectorAll('#touch button')) {
    const code = Number(button.dataset.code)
    button.addEventListener('pointerdown', event => {
      event.preventDefault()
      button.setPointerCapture(event.pointerId)
      button.classList.add('on')
      key(code, PRESS)
    })
    button.addEventListener('lostpointercapture', () => {
      button.classList.remove('on')
      key(code, RELEASE)
    })
    button.addEventListener('contextmenu', event => event.preventDefault())
  }
  addEventListener('blur', () => {
    down.clear()
    if (!stopped) guard(() => game.web_blur(page))
  })
  const leave = () => { if (!stopped) guard(() => keep(true)) }
  addEventListener('pagehide', leave)
  document.addEventListener('visibilitychange', () => { if (document.hidden) leave() })
  new ResizeObserver(() => { if (!stopped) guard(fit) }).observe(stage)
}

try {
  const reply = await fetch('thirst.wasm')
  if (!reply.ok) throw Error(`thirst.wasm: ${reply.status}`)
  game = (await WebAssembly.instantiate(await reply.arrayBuffer(), {})).instance.exports
  game.__wasm_call_ctors?.()
  open()
  saveControls()
  message.hidden = true
  canvas.hidden = false
  fit()
  listen()
  canvas.focus()
  frame()
} catch (error) {
  stopped = true
  console.error(error)
  fail('The game couldn\'t start. It needs an up-to-date browser with WebAssembly.')
}
