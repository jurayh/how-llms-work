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
  return new Function(code + '; return ' + ({'attention-variant':'attentionVariantModel','inference-workload':'inferenceWorkloadModel','post-training':'postTrainingModel','reasoning':'reasoningModel','core-ml':'coreMlModel','agents':'agentsModel','systems':'systemsModel','evaluation':'evaluationModel','rag':'ragModel','production':'productionModel','futures':'futuresModel','data':'dataModel','pretraining':'pretrainingModel','matrix':'matrixModel','practical-serving':'practicalServingModel','parameter-scaling':'parameterScalingModel','fine-tuning':'fineTuningModel','interpretability':'interpretabilityModel','reasoning-strategy':'reasoningStrategyModel','agent-improvement':'agentImprovementModel','subagents':'subagentModel','tiny-transformer':'tinyTransformerModel','architecture-knobs':'architectureKnobsModel','reasoning-verifier':'reasoningVerifierModel'})[name] + ';')();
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

const ev = extract('evaluation/index.html', 'evaluation');
const evm = ev({n:500,pA:0.62,pB:0.58,k:8,costPerAttempt:0.40,judgeFlip:0.15,trueWin:0.60});
assert.ok(Math.abs(evm.passA-(1-Math.pow(0.38,8)))<1e-12);
assert.ok(Math.abs(evm.judgeObserved-0.57)<1e-9);
assert.equal(evm.excludesZero,false);
assert.ok(evm.ciLow<0 && evm.ciHigh>0.09);
assert.ok(Math.abs(evm.costSuccessA-3.2/evm.passA)<1e-9);
const evBig = ev({n:5000,pA:0.62,pB:0.58,k:1,costPerAttempt:0.40,judgeFlip:0,trueWin:0.5});
assert.equal(evBig.excludesZero,true);
const loc = sys({paramsB:8,tokens:524288,gpus:64,matm:4096,mfu:0.45,zero:3,checkpoint:true,layers:32,width:4096,peakTflops:989,bandwidthTBs:3,localParamsB:8,localBits:4.5,localKvKiB:128,localContext:32768,localBatch:1,localRamGB:16,localBandwidthGBs:400});
assert.ok(Math.abs(loc.localWeightsGB-4.725)<1e-9);
assert.ok(Math.abs(loc.localKvGB-4.295)<0.01);
assert.equal(loc.localFits,true);
assert.ok(loc.localDecodeCeiling>80 && loc.localDecodeCeiling<90);
const rag = extract('rag/index.html', 'rag');
const rg = rag({docs:100000,docTokens:2000,chunkTokens:512,overlap:0.1,embedDim:1024,topK:50,packed:8,hybrid:true,outputTokens:500,inputPrice:2,outputPrice:8,rerankCost:0.002});
assert.equal(rg.chunks,434028);
assert.ok(Math.abs(rg.indexGB-1.111)<0.01,'rag index '+rg.indexGB);
assert.equal(rg.contextTokens,4096); assert.equal(rg.fits8k,true);
assert.ok(rg.recall>0.8 && rg.recall<0.95);
const rgBig = rag({docs:100000,docTokens:2000,chunkTokens:2048,overlap:0,embedDim:1024,topK:5,packed:8,hybrid:false,outputTokens:500,inputPrice:2,outputPrice:8,rerankCost:0.002});
assert.equal(rgBig.fits8k,false); assert.ok(rgBig.recall<rg.recall);
assert.equal(rgBig.packedEffective,5); assert.equal(rgBig.contextTokens,10240);
const prod = extract('production/index.html', 'production');
const pr = prod({requests:1000000,cacheHit:0.3,smallShare:0.7,smallCost:0.002,largeCost:0.02,feedbackRate:0.02,reviewShare:0.1,reviewMinutes:2});
assert.ok(Math.abs(pr.costDay-5180)<1e-9); assert.equal(pr.under5k,false);
assert.equal(pr.labels,20000); assert.equal(pr.reviews,2000); assert.ok(Math.abs(pr.reviewHours-66.6667)<0.01);
assert.ok(Math.abs(pr.sloMet-0.79)<1e-12);
const prCache = prod({requests:1000000,cacheHit:0.9,smallShare:0.7,smallCost:0.002,largeCost:0.02,feedbackRate:0.02,reviewShare:0.1,reviewMinutes:2});
assert.ok(prCache.costDay<pr.costDay && prCache.under5k);
const fut = extract('futures/index.html', 'futures');
const fu = fut({compute:80,algo:70,data:60,verify:45,robot:35,gov:50});
assert.ok(Math.abs(fu.capability-71.5)<1e-12); assert.equal(fu.bottleneck,'robotics'); assert.equal(fu.deployable,50);
const fuVerify = fut({compute:100,algo:100,data:100,verify:20,robot:90,gov:90});
assert.equal(fuVerify.bottleneck,'verification'); assert.ok(fuVerify.loopGain<1);
const dm = extract('data/index.html', 'data');
const mix = dm({budgetT:10, code:15, math:7});
assert(Math.abs(mix.tokens.code-1.5)<1e-9 && Math.abs(mix.epochs.code-5)<1e-9, 'mix epochs');
assert(Math.abs(Object.values(mix.shares).reduce((a,b)=>a+b,0)-1)<1e-9, 'shares sum to 1');
assert.equal(mix.verdict,'repetition heavy');
const preM = extract('pretraining/index.html', 'pretraining');
const prr = preM({paramsB:8,tokensT:2,context:8192,batch:128,docTokens:900});
assert(Math.abs(prr.ratio-250)<1e-9 && Math.abs(prr.flops-6*8e9*2e12)<1e6, 'pretraining scale');
assert(prr.steps>1900000 && prr.steps<1920000, 'steps '+prr.steps);
assert(prr.padWaste>0.88 && prr.padWaste<0.9, 'padding waste');
console.log('model tests pass: attention-variant, inference-workload, post-training, reasoning, core-ml, agents, systems, evaluation, rag, production, futures, data, pretraining, matrix');

const mx = extract('math/index.html', 'matrix');
const scores = mx({op:'scores', B:1, T:8192, d:4096, h:32, V:128256});
assert.equal(scores.flops, 2*8192*8192*4096);
assert.equal(scores.elems, 32*8192*8192);
assert.equal(scores.bytes, 32*8192*8192*2);
const mlp = mx({op:'mlp', B:2, T:1024, d:4096, h:32, V:128256});
assert.equal(mlp.flops, 2*2*1024*4096*4*4096);
const emb = mx({op:'embed', B:1, T:128, d:4096, h:32, V:128256});
assert.equal(emb.elems, 128*4096);
assert.ok(emb.flops > 1000*emb.elems, 'dense one-hot math dwarfs gather');
console.log('matrix model ok');

const ps = extract('inference/index.html', 'practical-serving');
const psm = ps({requests:100000,prompt:4000,output:500,cacheHit:0.3});
assert.equal(psm.uncached,2800); assert.equal(psm.cached,1200);
assert(Math.abs(psm.costDay-492)<1e-9,'practical serving cost '+psm.costDay);
assert(Math.abs(psm.ttftMs-136)<1e-9 && Math.abs(psm.totalSec-6.136)<1e-9);
const psCache = ps({requests:100000,prompt:4000,output:500,cacheHit:0.9});
assert(psCache.costDay<psm.costDay && psCache.ttftMs<psm.ttftMs,'cache helps cost and TTFT');
console.log('practical serving model ok');

const sc = extract('inference/index.html', 'parameter-scaling');
const scm = sc({smallB:0.8, bigB:8, bits:16, bandwidthGBs:2000, batch:1});
assert.ok(Math.abs(scm.small.weightsGB-1.6)<1e-9 && Math.abs(scm.big.weightsGB-16)<1e-9,'scaling weights');
assert.ok(Math.abs(scm.ratio-10)<1e-9 && Math.abs(scm.stepRatio-10)<1e-9,'scaling ratio 10x');
assert.ok(Math.abs(scm.big.stepMs-8)<1e-9 && Math.abs(scm.small.stepMs-0.8)<1e-9,'scaling decode floor');
const scq = sc({smallB:0.8, bigB:8, bits:4.5, bandwidthGBs:400, batch:32});
assert.ok(Math.abs(scq.ratio-10)<1e-9 && scq.big.throughput>scm.big.throughput,'scaling quant/batch keeps ratio');
console.log('parameter scaling model ok');

const ft = extract('post-training/index.html', 'fine-tuning');
const ftm = ft({goal:'style',method:'lora',examples:5000,tokensPerExample:1024,completionShare:0.4,epochs:2,paramsB:8});
assert.equal(ftm.completionTokens,2048000); assert.equal(ftm.trainTokens,10240000);
assert.ok(Math.abs(ftm.flops-6*8e9*10240000)<1e6 && ftm.memoryGB>16 && ftm.memoryGB<17,'fine-tuning lora arithmetic');
const ftFull = ft({goal:'deep',method:'full',examples:5000,tokensPerExample:1024,completionShare:0.4,epochs:2,paramsB:8});
assert.equal(ftFull.memoryGB,128); assert.ok(ft({goal:'knowledge',method:'lora',examples:100,tokensPerExample:128,completionShare:0.5,epochs:1,paramsB:8}).recommendation.startsWith('RAG'));
console.log('fine-tuning model ok');

const im = extract('interpretability/index.html', 'interpretability');
const im1 = im({sparsity:0.9,clamp:10}); assert.ok(im1.packable>10 && im1.bridge===100 && im1.coherence<50,'interpretability clamp');
const im0 = im({sparsity:0.5,clamp:0}); assert.ok(im0.packable<im1.packable && im0.bridge===0,'interpretability sparsity');
console.log('interpretability model ok');

const rs = extract('reasoning/index.html', 'reasoning-strategy');
const rsHigh = rs({difficulty:0.8,verifiability:0.9,base:0.55});
const rsLow = rs({difficulty:0.8,verifiability:0.1,base:0.55});
assert.ok(rsHigh.strategies[3].accuracy>rsLow.strategies[3].accuracy,'verifier value depends on verifiability');
assert.ok(rsHigh.strategies[1].accuracy>rsHigh.strategies[0].accuracy && rsHigh.strategies[2].tokens>rsHigh.strategies[1].tokens,'cot/vote tradeoff');
console.log('reasoning strategy model ok');

const ai = extract('agents/index.html', 'agent-improvement');
assert.equal(ai('skill').layer, 'Skills and prompts');
assert.equal(ai('model').layer, 'Model, effort, or routing');
assert.ok(ai('context').oracle.includes('Gold context') && ai('harness').move.includes('verifier'));
assert.equal(ai('unknown').layer, 'Data and evals');
console.log('agent improvement model ok');

const sa = extract('agents/index.html', 'subagents');
const saPar = sa({tasks:3,minutesEach:20,independence:0.8,mergeMinutes:10,childSuccess:0.9});
assert.equal(saPar.serialMinutes,60); assert.equal(saPar.parallelMinutes,38);
assert.ok(saPar.speedup>1.5 && saPar.totalWorkMinutes===70 && Math.abs(saPar.allSuccess-0.729)<1e-9,'subagent parallel math');
const saSer = sa({tasks:4,minutesEach:20,independence:0,mergeMinutes:10,childSuccess:0.9});
assert.ok(saSer.parallelMinutes>saSer.serialMinutes && saSer.verdict.includes('No wall-clock win'),'subagent serial trap');
assert.ok(sa({tasks:1,minutesEach:20,independence:1,mergeMinutes:0,childSuccess:0.9}).verdict.includes('just do it'),'subagent single');
console.log('subagent model ok');

const tiny = extract('transformer/index.html','tiny-transformer')();
assert.equal(tiny.X.length,5); assert.equal(tiny.X[0].length,3); assert.equal(tiny.Q[0].length,4);
assert.ok(tiny.weights.every((r,i)=>Math.abs(r.reduce((a,b)=>a+b,0)-1)<1e-9 && r.every((v,j)=>j>i?v===0:v>0)));
assert.ok(tiny.probs.every(r=>Math.abs(r.reduce((a,b)=>a+b,0)-1)<1e-9));
const last=tiny.probs[4], best=last.indexOf(Math.max(...last));
assert.equal(tiny.vocab[best],'mat');
assert.ok(Math.abs(Math.hypot(tiny.Qr[4][0],tiny.Qr[4][1])-Math.hypot(tiny.Q[4][0],tiny.Q[4][1]))<1e-9,'RoPE preserves pair length');
assert.equal(tiny.hidden[0].length,6); assert.equal(tiny.logits[0].length,8);

const knobs = extract('transformer/index.html', 'architecture-knobs');
const kBase = knobs({knob:'quality'});
assert.ok(Math.abs(kBase.base.total/1e9 - 7.505) < 0.01, 'knob baseline total ' + kBase.base.total);
assert.equal(kBase.base.kvKiB, 128);
assert.ok(Object.values(kBase.ratios).every(r => r === 1), 'quality knob changes no arithmetic');
const kLayers = knobs({knob:'layers'});
assert.ok(kLayers.ratios.kv === 2 && kLayers.ratios.depth === 2 && kLayers.ratios.total > 1.9 && kLayers.ratios.total < 2, 'layers linear, embedding fixed');
const kWidth = knobs({knob:'width'});
assert.ok(kWidth.ratios.total > 3.8 && kWidth.ratios.total < 4, 'width near-quadratic ' + kWidth.ratios.total);
assert.equal(kWidth.ratios.kv, 2);
const kHeads = knobs({knob:'heads'});
assert.ok(Math.abs(kHeads.ratios.total - 1) < 1e-12 && kHeads.ratios.kv === 1, 'heads at fixed width nearly free');
const kCtx = knobs({knob:'context'});
assert.ok(kCtx.ratios.total === 1 && kCtx.ratios.kv === 1 && kCtx.changed.kvTotalGiB/kCtx.base.kvTotalGiB === 2 && kCtx.ratios.flops > 1 && kCtx.ratios.flops < 1.2, 'context bills cache and attention only');
const kExp = knobs({knob:'experts'});
assert.ok(kExp.ratios.total > 1.9 && Math.abs(kExp.ratios.active - 1) < 1e-12, 'experts: total jumps, active flat');
const kPrec = knobs({knob:'precision'});
assert.ok(kPrec.ratios.weights === 0.5 && kPrec.ratios.decode === 0.5 && kPrec.ratios.total === 1, 'precision halves bytes only');
const kTok = knobs({knob:'tokens'});
assert.ok(kTok.ratios.train === 2 && kTok.ratios.total === 1 && kTok.ratios.decode === 1, 'tokens bill training only');
for (const knob of ['layers','width','heads','headwidth','mlp','vocab','context','experts','precision','tokens','quality']) {
  const r = knobs({knob});
  assert.ok(Object.values(r.ratios).every(Number.isFinite), knob + ' ratios finite');
}

const rv = extract('reasoning/index.html','reasoning-verifier');
assert.equal(rv({raw:'Final answer: \\boxed{\\frac{1}{2}}',expected:'0.5'}).correct,true);
assert.equal(rv({raw:'Final answer: 50%',expected:'0.5'}).correct,true);
assert.equal(rv({raw:'no marker here 12 and 34',expected:'42'}).failure,'extraction');
assert.equal(rv({raw:'Final answer: 36',expected:'42',failureHint:'reasoning'}).failure,'reasoning');
assert.equal(rv({raw:'Final answer: 1+x',expected:'x+1'}).correct,true);
console.log('reasoning verifier model ok');
