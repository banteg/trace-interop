# Replaying the gas comparison

Use Linux amd64, Docker, Go and jq. Run in a scratch directory containing the scripts and inputs from this folder, without the output directories. The four control images are the [December 23 builds](../../2026-12-23/eval/clients.lock.json). The tags in clients.yaml for these builds are local Docker image IDs. Load those images first, or adapt the IDs to your own controls. The Hive host used Go 1.27.5 for the execution-apis tools.

In the scratch directory, check out these three sources.

| Path | Source | Revision |
| --- | --- | --- |
| api | [execution-apis #895](https://github.com/ethereum/execution-apis/pull/895) | `9325ebeff63df851861d93cb7f66f6ad481fee9a` |
| hive | [Hive](https://github.com/ethereum/hive) | `3d79c09493e2d22b771bfc5e321d64e652a1a3f4` |
| nm | [Nethermind #16757](https://github.com/NethermindEth/nethermind/pull/16757) | `ecd5e6583366331e56f62a948ed9bd29930f5986` |

Build Hive and its upstream simulator from the original 30M revision first. The api checkout supplies the revised 1M fixture. Hive reads the supplied fixtures from the image and uses the upstream JSON comparator. The simulator Dockerfile in the scratch checkout is temporarily replaced for each run to package the baseline image and the one local fixture. The scripts restore the Dockerfile. Hive writes local Docker tags, including its default simulator and proxy tags.

```sh
(cd hive && go build -o hive .)
docker build --build-arg branch=fafca6049da399233f45ffbc2aa77358394a28ce \
  -t trace-interop-local/cap-sim:fafca604 hive/simulators/ethereum/rpc-compat
docker build --build-arg COMMIT_HASH="$(git -C nm rev-parse HEAD)" \
  -t trace-interop-local/nethermind:cap-ecd5e658 nm
docker run --rm trace-interop-local/nethermind:cap-ecd5e658 --version
(cd api && GOFLAGS=-buildvcs=false make fill build test)
cmp candidate.io api/tests/trace_call/trace-call-amsterdam-state-gas.io
(cd api/tools && GOFLAGS=-buildvcs=false go test ./...)
bash replay.sh
bash rejected.sh
bash collect.sh
```

The original run used a source archive for the generator and applied just the generator hunk before filling. Geth came from the tools module at `c76d4bb6f04a`. Among all 500 files in tests, only the storage fixture changed. The two images have identical hashes for rpc-compat, the schema and the other 25 trace fixtures. The locally built Nethermind image was `sha256:b16e5b3e0b882ab514e73a23014bf6e96c1628eea2dba6b5b4c106d2f19db930`.

Each suite.json is the original Hive suite result. The uncompressed bytes in details.log.gz retain its log offsets. The [regression tests](../../../tests/test_amsterdam_storage.py) read these files directly from this evidence directory. The verifier checks both complete 30M response alternatives and rejects a mix of them. The 1M case has only one budget. The extra CALL probe uses a Geth-generated reference to make differences observable. Agreement with that reference does not decide which client has the correct state charge.
