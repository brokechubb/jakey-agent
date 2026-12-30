# Spec Delta

## Purpose

Gives Jakey a self-custodial FatTips Solana wallet with full spending authority, community money tools, receipts, reconciliation, and recovery.

## ADDED Requirements

### Requirement: Canonical wallet
Jakey's wallet SHALL be the self-custodial Solana wallet created through FatTips and tied to his Discord identity; it SHALL be his only wallet.

#### Scenario: Wallet bootstrap
- **WHEN** the wallet service starts and no wallet exists
- **THEN** it creates one through FatTips, verifies the pubkey, and stores the key material encrypted

### Requirement: Key custody
The wallet service SHALL hold the private key or mnemonic encrypted at rest with owner-only permissions and SHALL NOT expose it to the agent or logs.

#### Scenario: Agent balance call
- **WHEN** the agent requests balance
- **THEN** it receives balance and pubkey only, never key material

### Requirement: Full authority
Jakey SHALL spend, tip, rain, airdrop, swap, and send externally without approval gates or hard spending caps.

#### Scenario: Large spend
- **WHEN** a task requests a spend larger than half the balance and funds suffice
- **THEN** the wallet executes it and may note the size

### Requirement: FatTips API rail
Tips, batch tips, rain, airdrops, external sends, swaps, and history SHALL use FatTips endpoints when available, with local signing as fallback.

#### Scenario: FatTips outage
- **WHEN** the FatTips API is unavailable but RPC is healthy
- **THEN** direct transfers and swaps continue through the local signer

### Requirement: Tip
The system SHALL tip a Discord-linked wallet in token or USD amount, record the receipt, and report both amounts and signature.

#### Scenario: Successful tip
- **WHEN** a task tips 0.05 SOL to a member with a wallet
- **THEN** one transfer occurs, the ledger records it, and the receipt includes the signature and remaining balance

### Requirement: Rain
Rain SHALL distribute a total evenly across explicit winners or recently active channel members, excluding bots and Jakey, with 2 to 20 eligible winners.

#### Scenario: Not enough wallets
- **WHEN** fewer than two eligible winners have wallets
- **THEN** the rain aborts and lists the missing recipients

### Requirement: Airdrop
The system SHALL create claimable airdrops with pot, token, duration, and max winners, post the claim message, track claims/expiry, and report or reclaim unclaimed funds where supported.

#### Scenario: Expired airdrop
- **WHEN** an airdrop expires
- **THEN** the tracker reports claimed and unclaimed amounts and reclaims if the API supports it

### Requirement: External send
The system SHALL send SOL or supported tokens to an external address through the FatTips external-send command or equivalent endpoint after validating the address.

#### Scenario: Invalid address
- **WHEN** the destination is not a valid base58 address
- **THEN** the send is rejected before signing

### Requirement: Reconciliation
Every mutation SHALL use an idempotency key and SHALL reconcile through history before retrying a timed-out request.

#### Scenario: Lost tip response
- **WHEN** a tip request times out after broadcast
- **THEN** reconciliation finds the transfer and does not tip twice

### Requirement: Serialized mutations
All wallet mutations SHALL pass through a single lock and SHALL invalidate cached balances on success.

#### Scenario: Concurrent tips
- **WHEN** two tips start together
- **THEN** they execute in sequence with accurate balances

### Requirement: Ledger and receipts
The wallet SHALL keep an append-only ledger with task, actor, type, amounts, counterparty, status, signature, and error, and SHALL post a receipt for every mutation.

#### Scenario: Failed send
- **WHEN** a send fails
- **THEN** the ledger records the failure and no success receipt is posted

### Requirement: Backups and restore
The system SHALL support mnemonic backup, checksum verification, and a restore path that reproduces the same pubkey.

#### Scenario: Restore drill
- **WHEN** the wallet service is restored from backup in staging
- **THEN** the derived pubkey matches and signing succeeds

### Requirement: Freeze
The owner SHALL be able to freeze mutations without stopping reads or the gateway, and unfreeze later.

#### Scenario: Freeze active
- **WHEN** the wallet is frozen and a tip is requested
- **THEN** the tip blocks with a frozen error until unfrozen

### Requirement: Incoming tips
Incoming tips SHALL be synced into the ledger and MAY trigger an in-character acknowledgement.

#### Scenario: Jakey tipped
- **WHEN** a member tips Jakey
- **THEN** the amount is recorded and Jakey may acknowledge it
