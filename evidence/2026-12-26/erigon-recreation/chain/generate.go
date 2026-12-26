// Six Shanghai transactions in block two. The last two blocks activate Cancun and Prague.
package main

import (
	"encoding/json"
	"fmt"
	"math/big"
	"os"

	"github.com/ethereum/go-ethereum/common"
	"github.com/ethereum/go-ethereum/consensus/beacon"
	"github.com/ethereum/go-ethereum/consensus/ethash"
	"github.com/ethereum/go-ethereum/core"
	"github.com/ethereum/go-ethereum/core/types"
	"github.com/ethereum/go-ethereum/crypto"
	"github.com/ethereum/go-ethereum/rlp"
)

func must(err error) {
	if err != nil {
		panic(err)
	}
}

func save(name string, v any) {
	b, e := json.MarshalIndent(v, "", "  ")
	must(e)
	must(os.WriteFile(name, b, 0644))
}

func main() {
	b, e := os.ReadFile("base.json")
	must(e)
	var genesis core.Genesis
	must(json.Unmarshal(b, &genesis))
	*genesis.Config.CancunTime = 50
	*genesis.Config.PragueTime = 60
	key, e := crypto.HexToECDSA(fmt.Sprintf("%064x", 1))
	must(e) // public fixture account
	factory := common.HexToAddress("0xfac7")
	// Empty input destroys the contract. Otherwise read slot zero, store 7, return the old value.
	runtime := common.FromHex("0x3660065733ff5b600054600052600760005560206000f3")
	init := append(common.FromHex(fmt.Sprintf("0x60%02x600c60003960%02x6000f3", len(runtime), len(runtime))), runtime...)
	// Copy the appended init code, deploy with salt zero, return the address.
	code := append(common.FromHex(fmt.Sprintf("0x60%02x6018600039600060%02x60006000f560005260206000f3", len(init), len(init))), init...)
	if len(code)-len(init) != 24 {
		panic(len(code) - len(init))
	}
	target := crypto.CreateAddress2(factory, [32]byte{}, crypto.Keccak256(init))
	genesis.Alloc[factory] = types.Account{Nonce: 1, Balance: new(big.Int), Code: code}
	genesis.Alloc[target] = types.Account{Nonce: 1, Balance: new(big.Int), Code: runtime, Storage: map[common.Hash]common.Hash{{}: common.HexToHash("0x07")}}
	save("genesis.json", genesis)
	signer := types.LatestSigner(genesis.Config)
	_, blocks, rs := core.GenerateChainWithGenesis(&genesis, beacon.New(ethash.NewFaker()), 6, func(i int, g *core.BlockGen) {
		g.SetPoS()
		if i >= 4 {
			g.SetParentBeaconRoot(common.BigToHash(big.NewInt(int64(i + 1))))
		}
		if i != 1 {
			return
		}
		for n := 0; n < 6; n++ {
			to := target
			var data []byte
			if n%3 == 1 {
				to = factory
			}
			if n%3 == 2 {
				data = []byte{1}
			}
			tx := types.MustSignNewTx(key, signer, &types.DynamicFeeTx{ChainID: genesis.Config.ChainID, Nonce: uint64(n), To: &to, Gas: 200000, GasTipCap: big.NewInt(1000000000), GasFeeCap: big.NewInt(3000000000), Data: data})
			g.AddTx(tx)
		}
	})
	f, e := os.Create("chain.rlp")
	must(e)
	for _, block := range blocks {
		must(rlp.Encode(f, block))
	}
	must(f.Close())
	for i, r := range rs[1] {
		if r.Status != 1 {
			panic(i)
		}
		fmt.Println(i, r.TxHash, r.GasUsed)
	}
	save("headblock.json", blocks[5].Header())
	save("block.json", blocks[1].Header())
	save("setup.json", map[string]any{"factory": factory, "target": target, "sender": crypto.PubkeyToAddress(key.PublicKey), "receipts": rs[1]})
}
