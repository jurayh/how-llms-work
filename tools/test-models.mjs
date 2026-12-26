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
  return new Function(code + '; return ' + ({'attention-variant':'attentionVariantModel','inference-workload':'inferenceWorkloadModel','post-training':'postTrainingModel','reasoning':'reasoningModel','core-ml':'coreMlModel','agents':'agentsModel','systems':'systemsModel'})[name] + ';')();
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

const post = extract('post-training/index.html', 'post-training');
const base = {beta:0.1,dpoBeta:0.1,chosenLogRatio:1,rejectedLogRatio:-1,rewards:[1,1,0,1,0,0,1,0],passRate:0.3,k:8,layers:32,matrices:7,rank:16,width:4096,paramsB:8};
const pm = post(base);
assert.ok(Math.abs(pm.margin - 2) < 1e-12);
assert.ok(Math.abs(pm.dpoLoss - (-Math.log(1/(1+Math.exp(-0.2))))) < 1e-12);
assert.ok(Math.abs(pm.groupMean - 0.5) < 1e-12);
assert.ok(Math.abs(pm.advantages.reduce((a,b)=>a+b,0)) < 1e-9, 'advantages sum to zero');
assert.ok(Math.abs(pm.passAtK - (1-Math.pow(0.7,8))) < 1e-12);
assert.equal(pm.loraParams, 32*7*2*16*4096);
const hacked = post({...base, beta:0.01});
const leashed = post({...base, beta:3});
assert.ok(hacked.proxyReward > leashed.proxyReward && hacked.trueQuality < pm.trueQuality, 'hacking curve shape');
const flat = post({...base, rewards:[1,1,1,1]});
assert.ok(flat.advantages.every(a=>a===0), 'no spread, no signal');

const rea = extract('reasoning/index.html', 'reasoning');
const rbase = {p:0.3,k:8,thinkTokens:4096,samples:8,msPerToken:8,kvKiBPerToken:128,baseAcc:0.45,gain:0.45,tau:1500,branch:4,depth:6,beam:8,threshold:0.6,goodMean:0.75,goodStd:0.15,badMean:0.45,badStd:0.2,baseRate:0.5};
const rm = rea(rbase);
assert.ok(Math.abs(rm.passAtK - (1-Math.pow(0.7,8))) < 1e-12);
assert.ok(rm.vote < 0.1 && rm.passAtK > 0.94, 'verifier ceiling far above vote at p=0.3');
const voteGood = rea({...rbase, p:0.6, k:9});
assert.ok(Math.abs(voteGood.vote - 0.7334) < 1e-3, 'majority lifts p=0.6');
assert.equal(rm.totalTokens, 32768);
assert.ok(Math.abs(rm.latencySec - 32.768) < 1e-9);
assert.ok(Math.abs(rm.kvGiB - 4) < 1e-9);
assert.equal(rm.nodes, 5461);
assert.equal(rm.beamCalls, 192);
const strict = rea({...rbase, threshold:0.9});
const loose = rea({...rbase, threshold:0.3});
assert.ok(strict.precision > loose.precision && strict.recall < loose.recall, 'threshold tradeoff');
assert.ok([rm,voteGood,strict,loose].every(m => [m.passAtK,m.vote,m.acc,m.precision,m.recall].every(Number.isFinite)));

const cm = extract('core-ml/index.html', 'core-ml');
const cmm = cm({examples:1000000,batch:256,epochs:3,prevalence:0.01,recall:0.9,fpr:0.01});
assert.equal(cmm.stepsPerEpoch, 3907); assert.equal(cmm.totalSteps, 11721);
assert.ok(Math.abs(cmm.tp-900)<1e-9 && Math.abs(cmm.fp-990)<1e-9);
assert.ok(Math.abs(cmm.precision-900/1890)<1e-12);
assert.ok(cmm.accuracy>0.989 && cmm.f1<0.65, 'accuracy trap');
const ag = extract('agents/index.html', 'agents');
const agm = ag({steps:20,stepSuccess:0.95,recovery:0.5,costPerAttempt:0.10,secondsPerAttempt:8,context0:4000,observationTokens:800});
assert.ok(Math.abs(agm.effectiveStep-0.975)<1e-12);
assert.ok(Math.abs(agm.successNoRecovery-Math.pow(0.95,20))<1e-12);
assert.ok(Math.abs(agm.success-Math.pow(0.975,20))<1e-12);
assert.ok(agm.success>0.60 && agm.successNoRecovery<0.36, 'recovery lifts horizon');
assert.equal(agm.contextTokens,20000);
assert.equal(agm.rereadTokens,20*4000+800*20*19/2);
assert.ok([agm.expectedAttempts,agm.expectedCost,agm.costPerSuccess,agm.latencySec].every(Number.isFinite));
const sys = extract('systems/index.html', 'systems');
const sy = sys({paramsB:8,tokens:524288,gpus:64,matm:4096,mfu:0.45,zero:3,checkpoint:true,layers:32,width:4096,peakTflops:989,bandwidthTBs:3});
assert.equal(sy.bytesPerParam,16);
assert.ok(Math.abs(sy.flops-6*8e9*524288)<1);
assert.ok(Math.abs(sy.stepSec-0.884)<0.01, 'step identity '+sy.stepSec);
assert.ok(Math.abs(sy.statePerGpu-16*8e9/64)<1);
assert.equal(sy.fits80,true);
assert.ok(sy.intensity>1000 && sy.bound==='compute-bound');
const decodeTile = sys({paramsB:8,tokens:524288,gpus:64,matm:1,mfu:0.45,zero:3,checkpoint:true,layers:32,width:4096,peakTflops:989,bandwidthTBs:3});
assert.equal(decodeTile.bound,'memory-bound');
const unsharded = sys({paramsB:8,tokens:524288,gpus:64,matm:4096,mfu:0.45,zero:0,checkpoint:true,layers:32,width:4096,peakTflops:989,bandwidthTBs:3});
assert.equal(unsharded.fits80,false);
assert.ok([sy.stepSec,sy.tokensPerSec,sy.totalPerGpu,sy.intensity,sy.allreduceGB].every(Number.isFinite));
console.log('model tests pass: attention-variant, inference-workload, post-training, reasoning, core-ml, agents, systems');
