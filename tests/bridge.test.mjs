import test from 'node:test'
import assert from 'node:assert/strict'
import { connect } from '../skills/melon-game-init/assets/bridge.mjs'

test('route only the expected host and instance, release on destroy', async () => {
  const calls = []
  let receive
  const origin = 'https://host.example'
  const parent = {postMessage: (msg, target) => calls.push([msg.type, msg.instanceId, target])}
  const frame = {parent, addEventListener: (_, fn) => receive = fn, removeEventListener: () => receive = null}
  const stage = new Proxy({}, { get: (_, name) => value => calls.push([name, value]) })
  connect(origin, stage, frame)
  const send = (type, id = '1', overrides = {}) => receive({origin, source: parent,
    data: {type, protocolVersion: 1, instanceId: id, payload:{locale:'zh'}}, ...overrides})
  await send('INIT','1',{origin:'https://wrong.example'})
  await send('INIT','1',{source:{}})
  await send('PAUSE')
  assert.equal(calls.length,0)
  await send('INIT')
  assert.deepEqual(calls[1],['READY','1',origin])
  await send('PAUSE','2')
  for (const type of ['SET_LOCALE','SET_MUTED','PAUSE','RESUME','DESTROY']) await send(type)
  assert.deepEqual(calls.slice(2).map(x => x[0]),['locale','mute','pause','resume','destroy'])
  assert.equal(receive,null)
})
