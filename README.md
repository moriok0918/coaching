# coaching

苫米地定理一覧（定理1〜40）に基づき、ゴール・抽象度・TCZ・未来原点などについての質問に回答するためのスキル。

回答では根拠となる定理の番号・名称・確認水準、中心式、前提条件をセットで示し、収束は降下条件・誤差境界などを満たす場合に限って述べる。条件の内容が一覧にない場合はその旨を明示し、一般論で補わない。一覧から導けない主張（主観的幸福の個人差、休憩・息抜きの処方など）は「導けない」と分けて答える。休憩・息抜きについては2026-12-22に定理一覧の出典である一次資料11件まで確認し、記載・処方・定式化がないことをSKILL.mdに記録した。理論の妥当性を問われた場合は、定理一覧の内部で導けることと外部的妥当性を分け、定理は著者の主張として述べる。

確認水準は次の通りである。

- **一次資料確認済み**：定理1、2、3、4、5、6A、6B、7、8、9、10、11、12、15、16、18、19、20、21、22、23、24、25、26、27、28、29、30、31、32、38、38′、39、40（定理3の別名「苫米地LUB抽象定理」も一次資料で確認済み）
- **部分確認**：該当なし（定理17・37は名称・主題のみ部分確認だが、定式化が未確認のため未確認に数える）
- **一覧のみ（一次資料未確認）**：該当なし
- **未確認**：定理14（名称・中心式のみ確認、前提条件は未確認）、17（主題のみ部分確認）、33、34、35、36、37（名称・主題のみ部分確認）。定式化済みとして使わない
- **欠番**：定理13（存在しない）

- `SKILL.md` — スキル本体（適用範囲、確認水準、回答ルール、中心概念の早見表、シミュレーションの型）
- `skill.yaml` — スキルのメタデータ
- `references/tomabechi-theorems.md` — 苫米地定理一覧（2026-12-09にユーザーが提示したもの。定理5・6A・6Bは2026-05-06公開の [認知潜在ポテンシャル理論（CLPT）](https://tomabechi.jp/CLPTpaperJA.html)、定理11・12は2026年公開の [苫米地進化論（5定理版）](https://tomabechi.jp/TomabechiEvolution5theoremsJA.html)、定理27は2026-08-09公開の [Theorem 27: Ignorance-Conditioned Volitional Formations](https://tomabechi.jp/TomabechiAvijjaSankharaEN.html)、定理13の欠番は2026-09-02公開の [認知潜在ポテンシャル自由エネルギー理論](https://tomabechi.jp/CognitiveLatentPotentialFreeEnergyTheoryJA.html)、定理38は同理論の [完全解説版](https://tomabechi.jp/CognitiveLatentPotentialFreeEnergyTheoryLayJA.html) 第10章（原論文『情報ポテンシャルと一般化自由エネルギー収支——定理38・39』の完全再録）、定理38′・39は同版第8章・第9章（学術版と同一の定理・証明とされる）、定理3の別名「苫米地LUB抽象定理」は [苫米地未来原点認知時間理論](https://tomabechi.jp/TomabechiTimeTheoryMin6JA.html)、定理40は2026-09-02初版・2026-10-03改訂版の [認知潜在ポテンシャル・エクセルギー理論](https://tomabechi.jp/CognitiveLatentPotentialExergyTheoryJA.html)、定理14の名称・中心式は [著者のX投稿](https://x.com/DrTomabechi/status/2118623042746376569)（保存は未実施）、定理7・8・9・18・28・29・30・31・32は [苫米地認知宇宙論〜仏法数理厳密証明 定理28–32――厳密定式化版](https://tomabechi.jp/TomabechiTheorems28to32JA.html)、定理10は完全解説版第5章、定理1・2・3・4・15・16・19・20・21・22・23・24・25・26は2026-12-20に [苫米地四法印定理――ミニマル13定理版](https://tomabechi.jp/TomabechiFourDharmaSealsMini13JA.html)、認知潜在ポテンシャル自由エネルギー理論、定理28–32厳密定式化版と照合、$C_{Self}$ の英語版の定義は [Tomabechi Time Theory](https://tomabechi.jp/TomabechiTimeTheoryMin6EN.html) に基づく。2026-12-12・2026-12-20更新）
- `references/glossary.md` — 用語・記号集（定義・値域・記号の衝突、未提示の明示）
- `references/burnout-diagnosis.md` — 燃え尽きの自由記述診断（見立て）の拡張手順。定理一覧には燃え尽き・疲労・回復の変数がないため、定理4・5・6A・6B・7・9の枠組みと理論外の負荷・回復要因を合成した手順であり、パターン分類は定理の結論ではない。医学的診断ではない
- `references/eval-questions.md` — 評価用質問例と期待される振る舞い
- `scripts/check.py` — 整合性チェック（定理項目・確認水準・出典URL・重複記述のドリフト検出）。`python3 scripts/check.py` で実行する

## 更新手順

一次資料が改訂された場合や新たな出典が確認できた場合は、定理一覧の該当項目と確認水準を更新し、SKILL.md・README.md・skill.yaml の重複記述（確認水準、未確認リスト、出典一覧）をあわせて直して、`python3 scripts/check.py` を通してからpushする。X投稿のような揮発性の高い出典は、保存の有無を項目に明記する。
