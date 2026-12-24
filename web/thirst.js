// Runs the game (thirst.wasm, built from web.blood) in this page: sends it keys and the time,
// shows its picture, and keeps its save in localStorage.

const DREW = 1, SAVE = 2, ERASE = 4, QUIT = 8, BROKEN = 16
const PRESS = 1, REPEAT = 2, RELEASE = 3
const ACTION_BIT = 0x1000000, CTRL_TAP = 57442, BINDINGS = 'thirst.controls'
const slot = document.getElementById('slot')
const query = new URLSearchParams(location.search)
const choice = query.get('demo') || query.get('slot') || '1'
const keyFor = id => id === '1' ? 'thirst.save' : 'thirst.save.' + id
function addSlot(id) {
  slot.querySelector('optgroup').append(new Option('Slot ' + id, id))
}
try {
  for (const key of Object.keys(localStorage).sort()) {
    const id = key.match(/^thirst\.save\.([1-9]\d*)(?:\.previous)?$/)?.[1]
    if (Number(id) > 3 && !Array.from(slot.options).some(o => o.value === id)) addSlot(id)
  }
} catch { /* store.get reports blocked storage */ }
slot.value = Array.from(slot.options).some(o => o.value === choice) ? choice : '1'
let selected = slot.value
// Even a mistyped practice URL must never drop into a real save slot.
if (query.has('demo') && Number(selected)) selected = slot.value = 'village'
const sample = !Number(selected)
let GAME = keyFor(selected)
const SETTINGS = 'thirst.settings'
let backup = GAME + '.previous'
const restore = document.getElementById('restore')
const recover = document.getElementById('recover')
const saves = document.getElementById('saves')
const status = document.getElementById('status')
let unreadable = false
let lastRead = '', pending = '', blocked = false

function report(text, error = false) {
  status.textContent = text
  status.classList.toggle('error', error)
}
const KEYS = {
  ArrowLeft: 57350, ArrowRight: 57351, ArrowUp: 57352, ArrowDown: 57353,
  Enter: 13, Escape: 27, Tab: 9, Backspace: 127, Shift: 57441,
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
  restore.hidden = recover.hidden = !current && !store.get(backup)
  if (!store.set(GAME, text)) {
    report('Save failed. Export before closing.', true)
    return
  }
  labelSlot(slot.selectedOptions[0], text)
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

// Only allocate after the player commits to a difficulty. Keep both the
// original and its backup available, including when the original is unreadable.
function freeSlot() {
  for (let i = 1; ; ++i) {
    const id = String(i), key = keyFor(id)
    if (!store.get(key) && !store.get(key + '.previous')) return id
  }
}

function prepareNewGame() {
  keep(true)
  if (pending) { report('Export unsaved progress before starting over.', true); return false }
  if (!lastRead && !store.get(backup) && !store.get(GAME)) return true
  const id = freeSlot()
  if (blocked && !unreadable) { report('Reload before switching slots.', true); return false }
  if (!Array.from(slot.options).some(o => o.value === id)) addSlot(id)
  const url = new URL(location.href)
  url.search = '?slot=' + id
  history.replaceState(null, '', url)
  selected = slot.value = id
  GAME = keyFor(id)
  backup = GAME + '.previous'
  lastRead = ''
  blocked = unreadable = false
  restore.hidden = recover.hidden = true
  report('New game in slot ' + id)
  return true
}

function changeSlot(next) {
  const url = new URL(location.href)
  url.search = Number(next) ? '?slot=' + next : '?demo=' + next
  location.assign(url)
}

function labelSlot(option, text) {
  const state = text ? summary(text).split(' | ')[0] || 'Unreadable' : 'Empty'
  option.textContent = 'Slot ' + option.value + ' · ' + state
}

function labelSlots() {
  for (const option of slot.querySelector('optgroup').children) labelSlot(option, store.get(keyFor(option.value)))
}

function browseSaves() {
  const list = document.getElementById('saveList')
  const error = document.getElementById('saveError')
  error.textContent = ''
  list.replaceChildren()
  if (!stopped) game.web_blur(page)
  function entry(id, previous) {
    const key = keyFor(id) + (previous ? '.previous' : '')
    const text = store.get(key)
    if (!text) return
    const row = document.createElement('article')
    const info = document.createElement('div')
    const heading = document.createElement('strong')
    heading.textContent = 'Slot ' + id + (previous ? ' · Backup' : id === selected ? ' · Selected' : '')
    const details = summary(text)
    const [level, ...progress] = details.split(' | ')
    if (level) heading.textContent += ' · ' + level
    info.append(heading, details ? progress.join(' · ') : 'Unreadable save · original kept')
    row.append(info)
    function button(title, action) {
      const item = document.createElement('button')
      item.textContent = title
      item.onclick = action
      row.append(item)
    }
    if (details) button(previous ? 'Restore copy' : 'Open slot', () => {
      if (store.get(key) !== text) { error.textContent = 'This save changed. Reopen All saves to refresh.'; return }
      if (!previous && id === selected && !stopped && text === lastRead) { saves.close(); return }
      if (!sample && !stopped) keep(true)
      if (pending) { error.textContent = 'Export your unsaved progress before switching.'; return }
      const target = previous ? freeSlot() : id
      if (previous && !store.set(keyFor(target), text)) { error.textContent = 'Could not copy backup. Original kept.'; return }
      stopped = true
      changeSlot(target)
    })
    button('Export', () => download(text, id + (previous ? '-backup' : '')))
    list.append(row)
  }
  for (const option of slot.querySelector('optgroup').children) {
    entry(option.value, false)
    entry(option.value, true)
  }
  if (!list.children.length) list.textContent = 'No saved campaigns found in this browser.'
  saves.showModal()
}

function saveControls() {
  labelSlots()
  document.getElementById('browse').onclick = browseSaves
  document.getElementById('closeSaves').onclick = () => saves.close()
  saves.onclose = () => { canvas.focus(); regainFocus() }
  document.querySelector('footer').addEventListener('click', event => {
    if (!saves.open && event.target.closest('button')) canvas.focus()
  })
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
  restore.hidden = recover.hidden = !store.get(backup)
  restore.onclick = () => {
    const text = store.get(backup)
    if (!text || !validSave(text)) return report('Backup unreadable. Original kept.', true)
    if (!stopped) keep(true)
    if (pending) return report('Export unsaved progress first.', true)
    const id = freeSlot()
    if (!store.set(keyFor(id), text)) return report('Could not restore. Original kept.', true)
    stopped = true
    changeSlot(id)
  }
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
      if (!validSave(text)) return report('Invalid or incompatible save.', true)
      if (!stopped) keep(true)
      if (pending || (blocked && !unreadable)) return report('Export this run before switching slots.', true)
      const target = freeSlot()
      if (!store.set(keyFor(target), text)) throw Error()
      stopped = true
      if (target === selected) location.reload()
      else changeSlot(target)
    } catch { report('Import failed. Check your file and storage.', true) }
  }
}

const nanoseconds = () => BigInt(Math.round(performance.now() * 1e6))

function summary(text) {
  const bytes = new TextEncoder().encode(text)
  const capacity = 256
  const ptr = game.blood_alloc(bytes.length + capacity, 16) >>> 0
  if (!ptr) return ''
  try {
    new Uint8Array(game.memory.buffer, ptr, bytes.length).set(bytes)
    const out = ptr + bytes.length
    const length = game.web_summary(ptr, bytes.length, out, capacity)
    return new TextDecoder().decode(new Uint8Array(game.memory.buffer, out, length))
  } finally { game.blood_free(ptr, bytes.length + capacity) }
}

function validSave(text) { return !!summary(text) }

function open() {
  lastRead = sample ? '' : store.get(GAME)
  const save = new TextEncoder().encode(sample ? selected : lastRead)
  const [fps, view] = store.get(SETTINGS).split(' ')
  let at = 0
  if (save.length) {
    at = game.blood_alloc(save.length, 16) >>> 0
    new Uint8Array(game.memory.buffer, at, save.length).set(save)
  }
  try {
    page = game.web_open(nanoseconds(), BigInt(Date.now()), Number(fps) || 60, view !== 'close', at, sample ? 0 : save.length)
    if (sample) {
      if (!game.web_scenario(page, at, save.length)) throw new Error('Unknown practice start')
    } else if (!blocked) report(lastRead ? 'Continue available' : 'New campaign')
  } finally { if (at) game.blood_free(at, save.length) }
  const layout = query.get('hud') ?? store.get('thirst.layout')
  if (/^[0-5]$/.test(layout)) game.web_layout(page, Number(layout))
  const bindings = new TextEncoder().encode(store.get(BINDINGS))
  if (bindings.length && bindings.length <= 512) {
    const ptr = game.blood_alloc(bindings.length, 16) >>> 0
    try {
      new Uint8Array(game.memory.buffer, ptr, bindings.length).set(bindings)
      game.web_bind(page, ptr, bindings.length)
    } finally { game.blood_free(ptr, bindings.length) }
  }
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
  const ptr = game.blood_alloc(512, 16) >>> 0
  try {
    const length = game.web_bindings(page, ptr, 512)
    if (length) store.set(BINDINGS, new TextDecoder().decode(new Uint8Array(game.memory.buffer, ptr, length)))
  } finally { game.blood_free(ptr, 512) }
  const packed = game.web_settings(page)
  if (packed >>> 9) store.set('thirst.layout', String((packed >>> 9) - 1))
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
  // Nearest-neighbour downscaling can erase whole strokes of the small menu font.
  canvas.style.imageRendering = scale < 1 ? 'auto' : 'pixelated'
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
      blocked = unreadable = true
      report('Unreadable save kept. ' + (restore.hidden ? 'Choose New game.' : 'Try Restore backup.'), true)
    }
    if ((said & ERASE) && !sample && store.get(GAME) === lastRead && !blocked) {
      try {
        localStorage.removeItem(backup)
        localStorage.removeItem(GAME)
        pending = lastRead = ''
        labelSlots()
        restore.hidden = recover.hidden = true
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
    if (!sample && kind === PRESS && game.web_starting(page, code) && !prepareNewGame()) return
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
    fail('Game paused after an error. Reload to continue, or open another slot below.')
  }
}

function fail(text) {
  message.textContent = text
  message.hidden = false
  canvas.hidden = true
  if (!sample && lastRead) {
    const fresh = document.createElement('button')
    fresh.textContent = 'New game in a free slot'
    fresh.onclick = () => changeSlot(freeSlot())
    message.append(document.createElement('br'), fresh)
  }
}

function codeOf(event) {
  if (event.ctrlKey || event.metaKey || event.altKey) return 0
  if (KEYS[event.key]) return KEYS[event.key]
  const letter = event.key.toLowerCase()
  return /^[a-z0-9 ,./=\[\]-]$/.test(letter) ? letter.charCodeAt(0) : 0
}

function regainFocus() {
  if (!stopped && !saves.open && !document.hidden) guard(() => game.web_focus(page, nanoseconds()))
}

function listen() {
  canvas.addEventListener('click', event => {
    canvas.focus()
    if (stopped) return
    const rect = canvas.getBoundingClientRect()
    const x = Math.floor((event.clientX - rect.left) * cols / rect.width)
    const y = Math.floor((event.clientY - rect.top) * rows / rect.height)
    guard(() => {
      const code = game.web_point(page, BigInt(x), BigInt(y))
      if (code) { key(code | ACTION_BIT, PRESS); key(code | ACTION_BIT, RELEASE) }
    })
  })
  stage.addEventListener('pointerdown', () => { canvas.focus(); regainFocus() })
  // Which code each key sent, so letting go of Shift first can't leave you walking.
  const down = new Map()
  let ctrlTap = false
  addEventListener('keydown', event => {
    if (saves.open) return
    if (event.target instanceof Element && event.target.closest('footer')) {
      if (event.key === 'Escape') { event.preventDefault(); canvas.focus() }
      return
    }
    if (event.target instanceof HTMLAnchorElement && (event.key === 'Enter' || event.key === 'Tab')) return
    // Wait for release so Ctrl+R, Ctrl+Tab and other chords never cast Mist.
    if (event.key === 'Control') {
      if (!event.repeat) ctrlTap = !event.altKey && !event.metaKey && !event.shiftKey
      return
    }
    if (!event.repeat) ctrlTap = false
    const code = codeOf(event)
    if (!code) return
    event.preventDefault()
    down.set(event.code, code)
    key(code, event.repeat ? REPEAT : PRESS)
  })
  addEventListener('keyup', event => {
    if (event.key === 'Control' && ctrlTap) {
      ctrlTap = false
      key(CTRL_TAP, PRESS)
      key(CTRL_TAP, RELEASE)
    }
    const code = down.get(event.code)
    down.delete(event.code)
    if (code) key(code, RELEASE)
  })
  for (const button of document.querySelectorAll('#touch button')) {
    const code = Number(button.dataset.code) | ACTION_BIT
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
  addEventListener('focus', regainFocus)
  function loseFocus() {
    ctrlTap = false
    down.clear()
    if (!stopped) guard(() => game.web_blur(page))
  }
  addEventListener('blur', loseFocus)
  const leave = () => { if (!stopped) guard(() => keep(true)) }
  addEventListener('pagehide', leave)
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { loseFocus(); leave() }
    else if (document.hasFocus()) regainFocus()
  })
  new ResizeObserver(() => { if (!stopped) guard(fit) }).observe(stage)
}

// Render the actual HUD and pause menu with a disposable practice page.
// No campaign is opened and no storage listeners run on the comparison page.
function compareLayouts() {
  const view = document.getElementById('comparison').content.cloneNode(true)
  const cols = 120, rows = 39, width = cols * 8, height = rows * 16
  const size = width * height * 4
  const ptr = game.blood_alloc(size, 16) >>> 0
  try {
    for (const [index, section] of view.querySelectorAll('section').entries()) {
      const practice = game.web_open(0n, 27n, 60, true, 0, 0)
      try {
        game.web_sample(practice, 1)
        game.web_layout(practice, index + 1)
        const pair = section.appendChild(document.createElement('article'))
        for (const label of ['In the village', 'Paused']) {
          if (pair.childElementCount) game.web_key(practice, KEYS.Escape, PRESS)
          game.web_frame(practice, BigInt(pair.childElementCount * 40_000_000), 0n, cols, rows, ptr, size / 4)
          const fig = pair.appendChild(document.createElement('figure'))
          fig.appendChild(document.createElement('figcaption')).textContent = label
          const shot = fig.appendChild(document.createElement('canvas'))
          shot.width = width
          shot.height = height
          const pixels = new Uint8ClampedArray(game.memory.buffer, ptr, size)
          shot.getContext('2d').putImageData(new ImageData(pixels, width, height), 0, 0)
        }
      } finally { game.web_close(practice) }
    }
  } finally { game.blood_free(ptr, size) }
  document.title = 'Thirst · Compare layouts'
  document.body.className = 'comparing'
  document.body.replaceChildren(view)
}

try {
  const reply = await fetch('thirst.wasm')
  if (!reply.ok) throw Error(`thirst.wasm: ${reply.status}`)
  game = (await WebAssembly.instantiate(await reply.arrayBuffer(), {})).instance.exports
  game.__wasm_call_ctors?.()
  if (query.get('compare') === 'hud') compareLayouts()
  else {
    saveControls()
    open()
    message.hidden = true
    canvas.hidden = false
    fit()
    listen()
    canvas.focus()
    frame()
    if (query.get('saves') === '1') browseSaves()
  }
} catch (error) {
  stopped = true
  console.error(error)
  fail(lastRead ? 'This slot could not open. Export a copy below or try another slot.' : 'The game couldn’t start. It needs an up-to-date browser with WebAssembly.')
}
