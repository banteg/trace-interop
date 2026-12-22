package main

import (
	"encoding/json"
	"fmt"
	"github.com/ethereum/go-ethereum/common"
	"github.com/ethereum/go-ethereum/consensus/beacon"
	"github.com/ethereum/go-ethereum/consensus/ethash"
	"github.com/ethereum/go-ethereum/core"
	"github.com/ethereum/go-ethereum/core/types"
	"github.com/ethereum/go-ethereum/crypto"
	"github.com/ethereum/go-ethereum/rlp"
	"math/big"
	"os"
)

func check(e error) {
	if e != nil {
		panic(e)
	}
}
func main() {
	raw, err := os.ReadFile("genesis.json")
	check(err)
	var genesis core.Genesis
	check(json.Unmarshal(raw, &genesis))
	// Public fixture key 1, funded by mined-probes.
	key, err := crypto.HexToECDSA(fmt.Sprintf("%064x", 1))
	check(err)
	to := common.HexToAddress("0x10001")
	// Write height to a fresh slot, return height. One ordinary call per block.
	genesis.Alloc[to] = types.Account{Balance: big.NewInt(0), Nonce: 1, Code: common.FromHex("0x438055435f5260205ff3")}
	data, err := json.Marshal(genesis)
	check(err)
	check(os.WriteFile("raw.json", data, 0644))
	signer := types.LatestSigner(genesis.Config)
	_, blocks, rs := core.GenerateChainWithGenesis(&genesis, beacon.New(ethash.NewFaker()), 4096, func(i int, g *core.BlockGen) {
		g.SetPoS()
		g.SetParentBeaconRoot(common.BigToHash(big.NewInt(int64(i + 1))))
		tx := types.MustSignNewTx(key, signer, &types.DynamicFeeTx{ChainID: genesis.Config.ChainID, Nonce: uint64(i), To: &to, Gas: 100000, GasTipCap: big.NewInt(1000000000), GasFeeCap: big.NewInt(3000000000)})
		g.AddTx(tx)
	})
	f, err := os.Create("chain.rlp")
	check(err)
	idx, err := os.Create("blocks.tsv")
	check(err)
	for i, b := range blocks {
		if len(rs[i]) != 1 || rs[i][0].Status != 1 {
			panic(i)
		}
		check(rlp.Encode(f, b))
		fmt.Fprintln(idx, i+1, b.Hash(), b.Transactions()[0].Hash(), rs[i][0].GasUsed)
	}
	check(f.Close())
	check(idx.Close())
}
