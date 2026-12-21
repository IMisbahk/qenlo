import assert from "node:assert/strict";
import test from "node:test";
import { Collection, type ExecutionMode, type GpuFilterMode } from "../src/index.js";

// config() runs (and must throw) before any native collection call, so these
// reject prototype-inherited names even though the native library is loaded
// on import.
const PROTOTYPE_KEYS = ["__proto__", "constructor", "toString", "hasOwnProperty", "valueOf"];

test("rejects prototype property names as backend", () => {
  for (const backend of PROTOTYPE_KEYS) {
    assert.throws(
      () => Collection.memory(3, { backend: backend as ExecutionMode }),
      { name: "RangeError", message: /unknown backend/ },
    );
  }
});

test("rejects prototype property names as GPU filter mode", () => {
  for (const gpuFilterMode of PROTOTYPE_KEYS) {
    assert.throws(
      () => Collection.memory(3, { gpuFilterMode: gpuFilterMode as GpuFilterMode }),
      { name: "RangeError", message: /unknown GPU filter mode/ },
    );
  }
});

test("still accepts valid backend and filter names", () => {
  using db = Collection.memory(3, { backend: "cpu", gpuFilterMode: "cpu-mask" });
  assert.equal(db.dimension, 3);
});
