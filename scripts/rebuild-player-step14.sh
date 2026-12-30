#!/usr/bin/env bash
# Rebuild the exact public Vector World step-14 player candidate in a NEW detached worktree.
# Usage: bash rebuild-player-step14.sh /path/to/vector-world /path/to/new-worktree
# No remote writes, no branch creation, no changes to the source checkout's index.
set -euo pipefail
if [[ $# != 2 ]]; then
  echo "Usage: bash $0 <existing vector-world clone> <new worktree directory>" >&2
  exit 2
fi
src=$(cd "$1" && pwd -P)
dest="$2"
if [[ "$dest" != /* ]]; then dest="$PWD/$dest"; fi
[[ ! -e "$dest" && ! -L "$dest" ]] || { echo "Refusing existing destination: $dest" >&2; exit 2; }
base=c24d267347167d932f0bc8b84139ff7ddfd53852
pin=56fb990766bda6a778aeee16ea7061308ba432b6
base_tree=031f1e56c44b5c59385326641c1f3e8a7841e388
git -C "$src" rev-parse --git-dir >/dev/null
if ! git -C "$src" cat-file -e "$base^{commit}" || ! git -C "$src" cat-file -e "$pin^{commit}"; then
  git -C "$src" fetch --no-tags origin refs/heads/main refs/heads/archive/verified-tools
fi
# A shallow clone may have the branch tips but not the pinned ancestors.
if ! git -C "$src" cat-file -e "$base^{commit}" || ! git -C "$src" cat-file -e "$pin^{commit}"; then
  git -C "$src" fetch --no-tags origin "$base" "$pin"
fi
git -C "$src" cat-file -e "$base^{commit}"
git -C "$src" cat-file -e "$pin^{commit}"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
read_blob() {
  git -C "$src" show "$pin:$1" > "$2"
}
verify_tree() {
  local name="$1" expected="$2" actual
  actual=$(git -C "$dest" write-tree)
  if [[ "$actual" != "$expected" ]]; then
    printf 'STOP %s expected %s got %s; inspect the isolated worktree.\n' "$name" "$expected" "$actual" >&2
    exit 3
  fi
  printf '%s %s OK\n' "$name" "$actual"
}
apply_blob() {
  read_blob "$1" "$tmp/input.patch"
  git -C "$dest" apply --index --check "$tmp/input.patch"
  git -C "$dest" apply --index "$tmp/input.patch"
}
step() {
  apply_blob "$2"
  verify_tree "$1" "$3"
}
git -C "$src" worktree add --detach "$dest" "$base"
verify_tree BASE "$base_tree"

# Step 1: nine byte chunks comprise a SINGLE cumulative patch.
p=source-baselines/creative-material-realism-1-exact
for n in 00 01 02 03 04 05 06 07 08; do
  read_blob "$p/part-$n" "$tmp/part-$n"
done
cat "$tmp"/part-* > "$tmp/full.patch"
printf '%s  %s\n' 978eb72245a3faad51ca3fb3dfa147764267d33437591cf3e7622078a8a8f463 "$tmp/full.patch" | sha256sum -c -
git -C "$dest" apply --index --check "$tmp/full.patch"
git -C "$dest" apply --index "$tmp/full.patch"
verify_tree STEP-01 5dd4c1943d799a302a314c49ae98295d1d745831
step STEP-02 reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/forward.patch be877b9b22679d4e270b4ed8cc42518af0345d64
# Step 3: exactly seven approved standalone patches, in order.
p=reviewed-receipts/helium-20261229-2002-default-material-edit/original
for file in \
  0001-VW-1836-P0-A1-A3-default-cel_crisp-style-remove-play.patch \
  0002-VW-1836-P1-B1-B3-organic-wood-grain-warp-end-grain-r.patch \
  0003-VW-1836-P1-C1-C4-calibrated-brick-kiln-shift-non-per.patch \
  0004-VW-1836-P1-D1-D3-distinct-metal-sheen-bands-footprin.patch \
  0005-VW-1836-P0-E1-direct-selected-move-handle-pure-edit_.patch \
  0006-VW-1836-P0-E2-E5-real-remove-button-Delete-Backspace.patch \
  0007-VW-1836-P2-F1-F2-joint-2x2-ablation-5-material-grey-.patch; do
  apply_blob "$p/$file"
done
verify_tree STEP-03 da34bdeb4d674ec84f37944408cbb4d72bb2c499
step STEP-04 reviewed-receipts/CREATIVE-WASD-1-20261229-2036/forward.patch dd5cc6f670139723b8c4f3823b859bb753e94c07
step STEP-05 reviewed-receipts/CREATIVE-WASD-LIVE-1-20261229-2116/forward.patch 75db890fb3a8557430a8454ddfdf7c083a34d8a7
step STEP-06 reviewed-receipts/CREATIVE-WASD-LIVE-R2-20261229-2122/forward.patch 79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017
step STEP-07 reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/forward.patch 754fd43538a82a850921c900cc053cf67258cbfd
step STEP-08 reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/forward.patch 6362b1f97723a99bd49b27b1a6cd4b782876c7af
step STEP-09 reviewed-receipts/CREATIVE-SAVE-1-20261230-1310/original/forward.patch 6419907613e2f81000c983add5cc6e52c00d6728
step STEP-10 reviewed-receipts/CREATIVE-UI-01-04-20261230-1514/worker/forward.patch b80bae64408c29c8adb8d39c101fb9f82d9940c1
step STEP-11 reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848/original/forward.patch 27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa
step STEP-12 reviewed-receipts/CREATIVE-CONTROL-POINT-AB-20261230-2238/forward.patch dbf3d3521d802af47274b6c674efe3551aa4482f
step STEP-13 reviewed-receipts/CREATIVE-DIRECT-BUILD-20261230-2310/forward.patch b80d57a7c1c5455fb2b68a9362f6bf1199918f97
step STEP-14 reviewed-receipts/CREATIVE-LINE-UI-20261230-2350/forward.patch ee9bf7321eac1730f894f1dbf511ef675c70a6ff
git -C "$dest" diff --quiet
printf 'REBUILT exact player source: %s\n' "$dest"
printf 'HEAD stays main base; staged tree is actual candidate. Do not reset or pull.\n'
printf 'For a clean local baseline commit only: git -C "%s" -c user.name=VectorWorld -c user.email=local@example.invalid commit -m "Local exact step-14 baseline"\n' "$dest"
