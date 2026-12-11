package main

// Run in cmd/hivechain in the pinned Hive tree with TRACE_BOUNDARY_OUTPUT
// pointing at a new directory. Only Hive's public fixture accounts are used.
import (
	"math/big"
	"os"
	"path/filepath"
	"testing"

	"github.com/ethereum/go-ethereum/common"
	"github.com/ethereum/go-ethereum/consensus/beacon"
	"github.com/ethereum/go-ethereum/consensus/ethash"
	"github.com/ethereum/go-ethereum/core"
	"github.com/ethereum/go-ethereum/core/rawdb"
	"github.com/ethereum/go-ethereum/core/types"
	"github.com/ethereum/go-ethereum/triedb"
)

func TestTraceBoundaries(t *testing.T) {
	out := os.Getenv("TRACE_BOUNDARY_OUTPUT")
	if out == "" {
		t.Fatal("set TRACE_BOUNDARY_OUTPUT")
	}
	if err := os.Mkdir(out, 0755); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"history", "reinclude-a", "reinclude-b", "transition"} {
		t.Run(name, func(t *testing.T) {
			// A/B share blocks 1..5. Identical signed transactions return NUMBER
			// and TIMESTAMP on competing heads. On history, a state change per block keeps
			// the old state off the live path of the last 128 trie layers.
			n := map[string]int{"history": 160, "reinclude-a": 6, "reinclude-b": 6, "transition": 5}[name]
			dir := filepath.Join(out, name)
			if err := os.Mkdir(dir, 0755); err != nil {
				t.Fatal(err)
			}
			cfg, err := (generatorConfig{chainLength: n, merged: true, lastFork: "prague",
				finalizedDistance: n - 3, outputDir: dir, outputs: []string{"genesis", "chain", "headblock", "forkenv", "headfcu"}}).withDefaults()
			if err != nil {
				t.Fatal(err)
			}
			g := newGenerator(cfg)
			marker := common.HexToAddress("0x1002")
			program := "0x436000524260205260406000f3"
			if name == "history" {
				program = "0x4360005260206000f3"
			}
			recipient := knownAccounts[1]
			if name == "transition" {
				// Block two's withdrawal is the only funding for the new sender.
				delete(g.genesis.Alloc, recipient.addr)
				program = "0x73" + recipient.addr.Hex()[2:] + "3160005260206000f3"
				for address, code := range map[string]string{
					"0x1100": "602a60005260206000f3", // return 42
					"0x1101": "602a60005500",         // attempt a storage write
					"0x1102": "ef01000000000000000000000000000000000000001100",
					"0x1103": "ef01000000000000000000000000000000000000001102",
					"0x1104": "ef01000000000000000000000000000000000000000004",
				} {
					g.genesis.Alloc[common.HexToAddress(address)] = types.Account{
						Nonce: 1, Balance: new(big.Int), Code: common.FromHex(code),
					}
				}
			}
			g.genesis.Alloc[marker] = types.Account{Balance: new(big.Int), Code: common.FromHex(program)}
			db := rawdb.NewMemoryDatabase()
			engine := beacon.New(ethash.NewFaker())
			genesis := g.genesis.MustCommit(db, triedb.NewDatabase(db, triedb.HashDefaults))
			g.clRequests[0] = [][]byte{}
			blocks, _ := core.GenerateChain(g.genesis.Config, genesis, engine, db, n, func(i int, b *core.BlockGen) {
				if i == n-1 && name == "reinclude-b" {
					b.OffsetTime(12)
				}
				g.setDifficulty(b)
				g.setParentBeaconRoot(b)
				count := 0
				if name == "history" {
					count = 1
				} else if name == "transition" {
					if i == 1 {
						count = 1
						b.AddWithdrawal(&types.Withdrawal{Address: recipient.addr, Amount: 1_000_000_000})
					} else if i == 2 {
						count = 2
					}
				} else if i == n-1 {
					count = 32
				}
				for j := 0; j < count; j++ {
					sender := knownAccounts[0]
					value := int64(0)
					if name == "transition" && j == 1 {
						sender = recipient
						value = 42
					}
					tx := types.NewTransaction(b.TxNonce(sender.addr), marker, big.NewInt(value), 60000, big.NewInt(2000000000), nil)
					signed, err := types.SignTx(tx, types.LatestSigner(g.genesis.Config), sender.key)
					if err != nil {
						t.Fatal(err)
					}
					b.AddTx(signed)
				}
				g.clRequests[uint64(i+1)] = b.ConsensusLayerRequests()
			})
			g.blockchain, err = g.importChain(engine, blocks)
			if err != nil {
				t.Fatal(err)
			}
			defer g.blockchain.Stop()
			if err := g.write(); err != nil {
				t.Fatal(err)
			}
			if name == "reinclude-a" || name == "reinclude-b" {
				var tail []*rpcRequest
				for _, block := range blocks[5:] {
					tail = append(tail, g.block2newpayload(block))
				}
				if err := g.writeJSON("tail.json", tail); err != nil {
					t.Fatal(err)
				}
			}
		})
	}
}
