// Shared tested model pattern: pages stay self-contained, so each pure model
// lives inline between MODEL markers. This harness extracts the exact page
// code and tests it, so diagram, readouts and challenge cannot drift from
// the tested function. Run: node tools/test-models.mjs
import { readFileSync } from 'node:fs';
import assert from 'node:assert';

function extract(file, name) {
  const html = readFileSync(new URL('../' + file, import.meta.url), 'utf8');
  const start = html.indexOf('/* MODEL:' + name + ' */');
  const end = html.indexOf('/* /MODEL:' + name + ' */');
  assert(start >= 0 && end > start, file + ' missing MODEL:' + name);
  const code = html.slice(start, end);
  assert(!/NaN|undefined/.test(code), name + ' contains placeholder');
  return new Function(code + '; return ' + (name === 'attention-variant' ? 'attentionVariantModel' : 'inferenceWorkloadModel') + ';')();
}

const attn = extract('transformer/index.html', 'attention-variant');
const mha = attn({variant:'mha', context:32768, batch:4, kvHeads:32});
const gqa = attn({variant:'gqa', context:32768, batch:4, kvHeads:8});
const mla = attn({variant:'mla', context:32768, batch:4, kvHeads:8});
assert.equal(mha.kibPerToken, 512);
assert.equal(gqa.kibPerToken, 128);
assert.ok(Math.abs(mla.kibPerToken - 36) < 1e-9);
assert.ok(mha.totalGiB > gqa.totalGiB && gqa.totalGiB > mla.totalGiB);
assert.equal(gqa.fits24, true);
assert.ok([mha,gqa,mla].every(m => Number.isFinite(m.totalGiB) && m.totalGiB > 0));

const work = extract('inference/index.html', 'inference-workload');
const pre = work({paramsB:8, prompt:32768, output:16, batch:1});
const dec = work({paramsB:8, prompt:128, output:1024, batch:1});
const bal = work({paramsB:8, prompt:2048, output:256, batch:4});
assert.equal(pre.dominant, 'prefill');
assert.equal(dec.dominant, 'decode');
assert.ok(Math.abs(bal.total - (bal.ttft + bal.decode)) < 1e-12);
assert.ok([pre,dec,bal].every(m => [m.ttft,m.decode,m.stepMs,m.throughput].every(Number.isFinite)));
// Batching: throughput rises, per-step latency rises too.
const b1 = work({paramsB:8, prompt:512, output:64, batch:1});
const b64 = work({paramsB:8, prompt:512, output:64, batch:64});
assert.ok(b64.throughput > b1.throughput && b64.stepMs > b1.stepMs);

// Prefill anatomy fields: 2PT dense math, attention T^2 term, KV written.
const pf = work({paramsB:8, prompt:8192, output:1, batch:1, layers:32, width:4096, kvKiBPerToken:128});
assert.equal(pf.flopsPerToken, 16e9);
assert.ok(Math.abs(pf.prefillFlops - 2*8e9*8192) < 1);
assert.ok(Math.abs(pf.attentionFlops - 2*32*8192*8192*4096) < 1);
assert.equal(pf.kvBytes, 128*1024*8192);
const pfLong = work({paramsB:8, prompt:131072, output:1, batch:1, layers:32, width:4096, kvKiBPerToken:128});
assert.ok(pfLong.attentionFlops > pfLong.prefillFlops, 'attention dominates at book length');
assert.ok([pf,pfLong].every(m => [m.prefillFlops,m.attentionFlops,m.kvBytes].every(Number.isFinite)));

console.log('model tests pass: attention-variant, inference-workload');
