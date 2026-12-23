// One adapter per iframe. Mount resolves only when the stage can accept input.
export function connect(hostOrigin, stage, frame = window) {
  const parent = frame.parent
  let id
  function send(type) {
    parent.postMessage({ protocolVersion: 1, instanceId: id, type }, hostOrigin)
  }
  async function receive({ origin, source, data }) {
    if (origin !== hostOrigin || source !== parent || data?.protocolVersion !== 1) return
    const { type, instanceId, payload = {} } = data
    if (!instanceId) return
    if (type === 'INIT' && !id) {
      id = instanceId
      try {
        await stage.mount(payload)
        if (id) send('READY')
      } catch (error) {
        if (id) send('ERROR')
        throw error
      }
      return
    }
    if (!id || id !== instanceId) return
    switch (type) {
      case 'SET_LOCALE': stage.locale(payload.locale); break
      case 'SET_MUTED': stage.mute(payload.muted); break
      case 'PAUSE': stage.pause(); break
      case 'RESUME': stage.resume(); break
      case 'DESTROY': dispose(); break
    }
  }
  function dispose() {
    frame.removeEventListener('message', receive)
    id = null
    stage.destroy()
  }
  frame.addEventListener('message', receive)
  return dispose
}
