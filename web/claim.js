/* A claim: "I found this first", kept safe by nothing but SHA-256.
   The key is a Winternitz one-time key (hash based, w = 16, 67 chains of 32 bytes), so a quantum computer that breaks the
   Ed25519 signature of a wallet still cannot forge it. Only two hashes go on Solana, in a memo. MIT License. */
(function (root) {
"use strict";
const text = new TextEncoder(), N = 32, CHAINS = 67, TOP = 15, PREFIX = "leanbeagle:claim:1:";
const sha = async (...parts) => { const all = parts.map(p => typeof p === "string" ? text.encode(p) : p), out = new Uint8Array(all.reduce((s, p) => s + p.length, 0)); let i = 0; for (const p of all) { out.set(p, i); i += p.length; } return new Uint8Array(await crypto.subtle.digest("SHA-256", out)); };
const hex = b => [...b].map(x => x.toString(16).padStart(2, "0")).join("");
const unhex = (s, size) => { if (typeof s !== "string" || !/^([0-9a-f]{2})*$/.test(s) || size && s.length !== 2 * size) throw new Error("This is not a claim that LeanBeagle made."); return new Uint8Array((s.match(/../g) || []).map(x => parseInt(x, 16))); };
const random = n => crypto.getRandomValues(new Uint8Array(n));

/* Each hash is bound to this key, its chain and its place in it. */
const chain = async (x, salt, i, from, to) => { for (let k = from; k < to; k++) x = await sha("leanbeagle/step", salt, new Uint8Array([i, k]), x); return x; };
const secret = (seed, i) => sha("leanbeagle/secret", seed, new Uint8Array([i]));
const rootOf = (salt, ends) => sha("leanbeagle/root", salt, ...ends);
const digits = async (rootKey, salt, message) => {
  const d = []; for (const b of await sha("leanbeagle/message", rootKey, salt, message)) d.push(b >> 4, b & 15);
  const sum = d.reduce((s, x) => s + TOP - x, 0); return [...d, sum >> 8, sum >> 4 & 15, sum & 15];
};
const newKey = async () => { const seed = random(N), salt = random(N); return { seed, salt, root: await rootFrom(seed, salt) }; };
const each = f => Promise.all(Array.from({ length: CHAINS }, (_, i) => f(i)));
const rootFrom = async (seed, salt) => rootOf(salt, await each(async i => chain(await secret(seed, i), salt, i, 0, TOP)));
const sign = async (key, message) => { const d = await digits(key.root, key.salt, message); return each(async i => chain(await secret(key.seed, i), key.salt, i, 0, d[i])); };
const verify = async (rootKey, salt, message, signature) => {
  if (!Array.isArray(signature) || signature.length !== CHAINS || signature.some(s => s.length !== N)) return false;
  const d = await digits(rootKey, salt, message); return hex(await rootOf(salt, await each(i => chain(signature[i], salt, i, d[i], TOP)))) === hex(rootKey);
};

const FIELDS = ["repo", "old", "new", "promise", "what"];
const canonical = find => JSON.stringify(FIELDS.map(k => [k, String(find[k] || "")]).concat([["nonce", find.nonce]]));
const fingerprint = find => sha("leanbeagle/find", canonical(find));

/* The private receipt, and the memo that goes on chain. The nonce keeps others from guessing the find from its hash. */
const make = async find => {
  const key = await newKey(), kept = { ...Object.fromEntries(FIELDS.map(k => [k, String(find[k] || "").trim()])), nonce: hex(random(N)) };
  return { kind: "leanbeagle-receipt", version: 1, find: kept, seed: hex(key.seed), salt: hex(key.salt), root: hex(key.root), memo: PREFIX + hex(await fingerprint(kept)) + ":" + hex(key.root), tx: null };
};
/* Uses the one-time key. After this the seed must not sign anything else. */
const open = async (receipt, who) => {
  if (receipt.kind !== "leanbeagle-receipt") throw new Error("This is not a receipt.");
  const key = { seed: unhex(receipt.seed, N), salt: unhex(receipt.salt, N), root: unhex(receipt.root, N) };
  const says = `I found this first: ${hex(await fingerprint(receipt.find))}\nCredit: ${who}`;
  return { kind: "leanbeagle-proof", version: 1, find: receipt.find, credit: who, salt: receipt.salt, root: receipt.root, tx: receipt.tx, signature: (await sign(key, says)).map(hex) };
};
const check = async proof => {
  if (!proof || proof.kind !== "leanbeagle-proof" || proof.version !== 1) throw new Error("This is not a proof that LeanBeagle made.");
  const finger = hex(await fingerprint(proof.find)), rootKey = unhex(proof.root, N);
  const signed = await verify(rootKey, unhex(proof.salt, N), `I found this first: ${finger}\nCredit: ${proof.credit}`, (Array.isArray(proof.signature) ? proof.signature : []).map(s => unhex(s, N)));
  return { signed, memo: PREFIX + finger + ":" + proof.root };
};

/* Solana: one memo instruction, as a legacy transaction with an empty place for the wallet's signature. */
const ABC = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz", MEMO = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr";
const b58 = bytes => { let n = 0n, s = ""; for (const b of bytes) n = n * 256n + BigInt(b); while (n) { s = ABC[Number(n % 58n)] + s; n /= 58n; } for (const b of bytes) { if (b) break; s = "1" + s; } return s; };
const unb58 = (s, size) => { let n = 0n; for (const c of s) { const i = ABC.indexOf(c); if (i < 0) throw new Error("Not a Solana address."); n = n * 58n + BigInt(i); } const out = []; while (n) { out.unshift(Number(n % 256n)); n /= 256n; } for (const c of s) { if (c !== "1") break; out.unshift(0); } if (size && out.length !== size) throw new Error("Not a Solana address."); return new Uint8Array(out); };
const short = n => n < 128 ? [n] : [n & 127 | 128, n >> 7];
const memoTransaction = (payer, blockhash, memo) => {
  const data = text.encode(memo);
  return new Uint8Array([1, ...new Uint8Array(64), 1, 0, 1, 2, ...unb58(payer, 32), ...unb58(MEMO, 32), ...unb58(blockhash, 32), 1, 1, 1, 0, ...short(data.length), ...data]);
};
const api = { make, open, check, memoTransaction, b58, unb58, hex, unhex, PREFIX, MEMO, _: { newKey, sign, verify, digits, fingerprint } };
if (typeof module === "object" && module.exports) module.exports = api; else root.Claim = api;
})(typeof self !== "undefined" ? self : globalThis);
