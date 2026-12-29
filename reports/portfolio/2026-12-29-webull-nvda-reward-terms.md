# Webull NVDA reward: the terms (29 Dec 2026)

**CEO (皮褸黃).**

**Source.** Five screenshots the Owner sent in chat on Tue 29 Dec 2026. They show the Webull HK app page 「500現金券禮包」, terms §1–§8.10, in Chinese. The screenshots are not stored in the repo (firm rule). Below, the key clauses are quoted in Chinese, followed by the CEO's English reading.
- **The Chinese text governs** (§8.9: 「如中英文條款有所差異，一概以中文版本為準」).
- **Webull has the final say** on its data and on any dispute (§8.2, §8.8).
- [D] marks CEO arithmetic on the terms' own figures.

**Read-only check, 29 Dec ~10:30 UTC.** `get_account_positions` and `get_account_balance` returned:
- NVDA 0.01415 sh, cost 0.00, unrealized +2.01;
- USD cash 0.01 (available to withdraw 0.01);
- no change since the 23 Dec pull (`reports/portfolio/2026-12-23-webull-readonly-log.md`).

No order tool was loaded or called.

## 1. How the share was given

**What triggers it** (§3, §6.3.2). The share is given after the user presses the button 「取消出金領取獎賞」 ("cancel the withdrawal and claim the reward") on the terms page. The other choice on the page is 「不感興趣，繼續出金」 ("not interested, continue the withdrawal").

**Size and timing** (§3, §6.3.1). It is worth about US$2 of NVDA, priced at the close the day before eligibility. It arrives within 7 working days.

**Arrival date.** Not known to the firm.
- The 16 Dec pull showed no positions (`reports/portfolio/2026-12-16-webull-readonly-log.md` :9).
- The 23 Dec pull showed 0.01415 sh.
- So it arrived **between 17 and 23 Dec 2026** [D]. The exact date shows in the app under 【菜單】→【快捷入口】→【我的獎勵】 (§6.1).

**Limits** (§7.5, §1). Once per customer: 「每位合資格客戶只可享獎賞一次」. The campaign runs 20 Jan 2026 16:00 to **30 Dec 2026 15:59**.

**No conditions on cash.** The terms set no condition on cash staying in the account. The only holding condition is on the NVDA share count (§2 below).

## 2. The vouchers: what keeping the share earns

- **Total** (§3, §4). HK$500 in cash vouchers: 10 periods × 5 vouchers × HK$10 (HK$50 per period).
- **Holding condition** (§5.2). 「在贈股到帳當日起計，每連續30日內每日之NVDA股票股數必須維持或大於贈股到帳當日之股數」: on **every day** of each 30-day period, the NVDA share count must be at least the count on the arrival day (0.01415).
- **Selling ends the vouchers** (§4, §5.3).
  - 「一旦贈股在成功領取到贈股當天後的10個月內被賣出，則不能獲發餘下所有現金券」: a sale within 10 months of arrival forfeits all remaining vouchers.
  - Missing the condition in any one period also forfeits all remaining vouchers.
  - The worked example (§8.10) shows that the test is the share count at 23:59 each day.
- **Issue dates** (§6.2.1). Day 30, 60, 90 … 300 after arrival. The terms call these dates indicative; they may slip, and public holidays push them back.
  - [D] On an arrival of 17–23 Dec, the first issue falls on **16–22 Jan 2027** and the last (day 300) on **13–19 Oct 2027**.
- **Use them or lose them** (§6.2.2).
  - Each voucher must be used **within 60 days** of issue.
  - It can only be used on **a buy order** for HK stocks, US stocks, or long US options.
  - Unused vouchers lapse, and Webull does not reissue them.
  - On US orders, HK$ is converted at the fixed rate **HKD:USD = 1:0.1274**.
- **One voucher per order** (§7.7). 「一張現金券只可用於兌換一筆買入交易訂單」: one voucher redeems one buy order. The terms do not say whether one order can take more than one voucher. Once redeemed, a voucher cannot be withdrawn (§7.1, §7.7).
- **Payment** (§6.2.3). Redeemed cash is paid weekly, in HKD, before the next Thursday.
- **Webull can change or end it** (§7.6, §8.5). Webull may replace the reward with one of equal value or end the promotion at any time. **The vouchers are not guaranteed.**
- **Not a recommendation** (§7.2, §8.1). Webull says the gift is not advice to buy, sell or hold.

## 3. CEO arithmetic [D], at the terms' fixed rate

| Item | HK$ | US$ |
|---|---|---|
| One voucher | 10 | 1.274 |
| One period (5 vouchers) | 50 | 6.37 |
| All 10 periods (50 vouchers) | 500 | 63.70, about 1.02% of LNW US$6,231.00 (`reports/portfolio/2026-12-29-snapshot.md`) |
| The share itself | | 2.01 (Webull read-only, 29 Dec) |

**Using every voucher takes 50 separate buy orders** (one per voucher, §7.7, unless one order can take more than one), about 5 in each 60-day window.

**Webull HK charges US$0** commission and platform fee on US stocks and ETFs, and regulatory fees of a few cents (`reports/risk/2026-11-28-v1-fee-evidence.md` :11, :31). So a voucher would not be used up by commission. The spread and slippage still apply.

## 4. Where this meets the firm's rules (for the CRO)

- **The CRO's 23 Dec §4** recommends selling the share "without urgency", under L-1 to L-3. If the share is held, NVDA counts as Tier A / IT, and `stop_required` applies at 老詹's weekly close below 108.00.
  - That ruling was made **before the firm knew** that a sale forfeits the vouchers.
  - It was also made before the firm knew that a stop-out sale would forfeit them.
- **The vouchers only have value if the Owner places buy orders at Webull.** Three of the CRO's rules bear on that:
  - **QE-2** bars any buy ticket that adds technology or AI exposure.
  - **QE-3** limits purchases with the Futu cash to T-bills of one year or less, or a government money fund.
  - **QE-5** makes L-1 to L-5 bind every ticket of any size.
  - Webull's cash is US$0.01.
- **No buy is approved today.**

**Open question for the Owner:** the exact arrival date, from 【我的獎勵】.

*Research, not advice. The AI cannot predict markets. No agent places orders.*
