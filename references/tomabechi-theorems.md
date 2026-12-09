<!-- GitHub表示用に表記を調整: ^* は ^{\ast}、\; は \quad、\| は \Vert、\{ \} は \lbrace \rbrace に置換し、インラインで描画されない一部の式は $$ のディスプレイブロックで表示。定理の内容は原文と同一。 -->
## 定理1から10

- **定理1：苫米地主定理／個人TCZ収束定理**
    - 中心式： $\pi_c = \arg\min \int\quad  V_0 dt \Rightarrow dist(x(t), TCZ^{cl}_1(t;x_0)) \to 0$
    - 条件：反復ホライズン実装で、残差 $\Phi_1$ について降下条件と誤差境界を別に仮定する。arg min の存在や有限地平最適性だけからは収束は出ない。
- **定理2：共有TCZ収束定理**
    - 中心式： $\pi_i = \arg\min_{u_i} \int\quad  (V_{0,i} + \sum_j \gamma_{ij} S_{ij}) ds \Rightarrow dist(\mathbf{x}(t), TCZ_{shared,cl}(t)) \to 0$
    - 条件： $S_{ij}=0 \iff h_i(x_i)=h_j(x_j)$、結合グラフの連結性、共有零集合の非空性、降下条件。収束先は共有TCZであり、個々の $TCZ_i$ ではない。
- **定理3：抽象的共有TCZ収束定理／苫米地LUB抽象定理**
    - 中心式： $\mathcal{A}(x)=0 \iff \varphi(x)=LUB(W_1,\dots,W_N)$、 $\mathcal{A}(t) \to 0$
    - 展開形： $\pi_i = \arg\min \int\quad  (V_{0,i} + \sum_j \gamma_{ij} S_{ij} + \eta_i \mathcal{A}_i) ds \Rightarrow \Vert\iota(\varphi_i(x_i(t))) - \iota(L^{\ast})\Vert \to 0$、ただし $L^{\ast} = \lor W_i$
- **定理4：苫米地臨場感加重定理**
    - 中心式： $\tilde{V} = V_0 - \kappa P Q$、 $\pi_{cP} = \arg\min \int\quad  \tilde{V} ds \Rightarrow dist(x(t), \Omega_P(t)) \to 0$
    - $Q$ を固定した偏微分は $\partial \tilde{V}/\partial P = -\kappa Q$。特定未来が局所アトラクタになるには、別に谷分離や降下条件が必要。
- **定理5：未確認**
    - 公開資料に定理5としての定式化なし。バランスホイール定理としての式は、公開論文からは検証できないため、修正版として提示しない。
- **定理6：未確認**
    - 定理9で $K_G = P \cdot Q^+ \cdot E \cdot C_{Self}$ とされ、 $E$ は「定理6Aのエフィカシー」と説明されているのみで、6Aの式自体は公開されていない。6A／6Bへの分割や $\varepsilon$ の式も公開資料では確認できない。
- **定理7：苫米地真のゴール定理／ゴール外部性・制御再構成定理**
    - 条件： $G \notin TCZ_0$、 $dist(G,TCZ_0) > \varepsilon$、Selfによる設定可能性、 $C_{Self}(G) > 0$、制御再構成可能性
    - ゴール条件付き汎関数： $J_G[u] = \int_t^T V_0(x(\tau),\tau) d\tau + \lambda d(x(T),G)^2$。到達可能性は主張しない。
- **定理8：苫米地未来原点認知時間定理**
    - 中心式： $J_G[u] = \int_t^T V_0 d\tau + \lambda d(x(T),G)^2$、 $u^{\ast}(t;G) = \arg\min J_G[u]$
    - 終端条件 $W_G(\cdot,T) = \lambda d(\cdot,G)^2$ を持つHJBにより、現在の制御が未来から決まる。実効的方向は $G \to u^{\ast}(t;G) \to I(p|G)$。物理時間の逆行ではない。
- **定理9：苫米地未来原点ゴール達成定理**
    - 条件： $K_G = P \cdot Q^+ \cdot E \cdot C_{Self} \ge K_{crit}$、残差 $[\Phi_G - \theta_G]^+$ に対する降下条件と誤差境界
    - 結論： $dist(x(t), TCZ_G(t)) \to 0$。 $K_G \ge K_{crit}$ だけでは降下は従わない。
- **定理10：苫米地認知宇宙定理／LUB基準認知時間定理**
    - 定義： $\tau_L(x) = d_L(x, G_L)$
    - 条件付き結論： $d\tau_L/dt \le -c_L \tau_L$、 $c_L > 0$ が成り立つなら $\tau_L(t) \to 0$、したがって $x(t) \to G_L$。降下は最適性から導かれるのではなく、仮定A8に置かれた仮定である。

## 定理11から20

- **定理11：未確認**
    - 公開資料に象徴文化生成定理としての定式化なし。
- **定理12：未確認**
    - 公開資料に進化定理としての定式化なし。定理18の言語能力の適応度とは別物として扱う。
- **定理13：未確認、欠番ではない**
    - 公開資料に定理13の定式化なし。四法印版は26定理体系の番号を詰め直さないと述べており、13だけ意図的空番という説明は公開資料と整合しない。
- **定理14：未確認**
    - 公開資料に定理14としての定式化なし。
- **定理15：苫米地認知物理エントロピー交換・保存定理**
    - 定義： $S_{gen} := S_{phys} + \sum_{\alpha>0} w_\alpha H_\alpha$
    - 結論： $dS_{gen}/dt = \Pi(t) \ge 0$、 $\Pi = 0$ a.e. $\iff$ $S_{gen}$ 一定。認知側の構造化量は $\sum w_\alpha [H_\alpha(t_1)-H_\alpha(t_2)] = [S_{phys}(t_2)-S_{phys}(t_1)] - \int\quad  \Pi \le S_{phys}(t_2)-S_{phys}(t_1)$ で上から抑えられる。公開版に外からのエントロピー流 $\dot{S}_e$ の項はない。A6′とVitaliで項別微分を正当化する。
- **定理16：苫米地自己意識存在・発生定理**
    - 中心式： $SC_{i,h} = \varprojlim K_{i,\alpha}(h) \ne \emptyset$、 $\exists S_{i,h}^{\ast} : F_{i,h}(S_{i,h}^{\ast}) = S_{i,h}^{\ast}$
    - 存在は位相から、一意性は縮小性 $L<1$ から来る。固定点は履歴 $h$ に相対的で、全履歴共通の実体ではない。 $d_{SC}(F^n S_0, S_{i,h}^{\ast}) \le L^n d_{SC}(S_0, S_{i,h}^{\ast})$
- **定理17：未確認**
    - 公開資料に他者認識定理としての定式化なし。
- **定理18：苫米地内省言語進化定理**
    - 条件： $I(Z;M_\ell|Y) > 0$、 $H(Z|Y) < \infty$、言語なし方策が空記号で埋め込める、適応度 $F(\ell) = \int_0^T [B(t,\ell)-C(t,\ell)] dt$ で区間 $(\ell_a,\ell_b)$ 上 $\partial_\ell B > \partial_\ell C$
    - 結論： $H(Z|Y,M_\ell) < H(Z|Y)$、 $\Pi_0 \subseteq \Pi_\ell$、 $\partial F/\partial \ell > 0$（区間上）。能力の単調増加には別条件が必要。
- **定理19：苫米地自由意思定理**
    - 定義：

      $$\mathcal{F}_i(\alpha) := \sup_{d,\pi} I(G_d;Y_d^\pi|X_d)$$
    - 結論： $\alpha \preceq \beta \Rightarrow \mathcal{F}_i(\alpha) \le \mathcal{F}_i(\beta)$、 $\mathcal{F}_i(0)=\min$、 $\mathcal{F}_i(\top)=\max$。正規化 $f_i(\alpha) = [\mathcal{F}_i(\alpha)-\mathcal{F}_i(0)]/[\mathcal{F}_i(\top)-\mathcal{F}_i(0)]$ で $f_i(0)=0$、 $f_i(\top)=1$。決定論的単射方策で $I(G;Y|X)=H(G|X)$ を達成でき、ランダム性は不要。
- **定理20：苫米地象徴臨場感方向性定理**
    - 条件20.A、20.Bのもとで $\dot{D} \le -c \Vert\nabla D\Vert_M^2 < 0$、 $\langle \dot{x}, du_\sigma \rangle_{M^{-1}} = -\dot{D} > 0$。さらにPL型境界で $D(t) \le D(0)e^{-2\mu c t}$、 $dist(x(t), Z_{u_\sigma}) \to 0$。これは部分情報内の特定LUBへの方向であり、方向の正しさの証明ではない。

## 定理21から32

- **定理21：苫米地包摂半順序臨場感方向性定理**
    - 定義：

      $$\tilde{V}_{\mu,p} := V_0 - \kappa p S_{\mu i}$$

      $p_{crit} := (1/\kappa m)\max\lbrace\beta, B/r\rbrace$
    - 結論： $p > p_{crit}$ なら $\tilde{V}_{\mu,p}$ は $U_b$ 内部に一意の最小点 $x_b^{\ast}$ を持ち、 $\Vert x_b^{\ast} - x_b\Vert \le B/c$、 $c = \kappa p m - \beta > 0$、閉ループは $x_b^{\ast}$ へ指数収束する。
- **定理22：苫米地高高度LUB臨場感定理**
    - 更新： $u_{n+1} = u_n \lor v_{n+1} \Rightarrow u_n \prec u_{n+1}$、段階ごとに指数安定。

      $$\mathcal{F}_i(u_n) \le \mathcal{F}_i(u_{n+1})$$

      $$u_\infty = \lor u_n \preceq \top$$

      消去ではなく包摂による上昇である。
- **定理23：諸行無常定理**
    - 条件23-A：持続的厳密散逸 $\int_{t_1}^{t_2} \Pi_{gen} ds > 0$
    - 結論：任意の $t_1 < t_2$ について完全状態 $z(t_2) \ne z(t_1)$。条件23-Bのもとで $TCZ_{n+1}^{cl} \ne TCZ_n^{cl}$。有限段で固定しない。
- **定理24：一切皆苦定理**
    - 条件： $a \prec \top$、条件24-A（空未満では $V_a = 0$ をほぼ至る所で維持する方策なし）、有限コスト方策の存在、最小の達成
    - 結論： $J_{a,\rho}^{\ast}(x,T) > 0$
- **定理25：諸法無我定理**
    - 結論： $\lnot \exists S_0 \forall h : F_{i,h}(S_0) = S_0$、 $\forall d \in \mathfrak{D} \quad  \forall \alpha \in \mathbb{L} : \lnot Atman(d,\alpha)$
    - 条件：25-Aから25-D、特に履歴感応性と関係的機能完備性25-D。定理16の履歴相対的固定点の存在と両立する。
- **定理26：涅槃寂静定理**
    - 定義：

      $$\mathcal{N}_\top(T) = \mathcal{B}_{alive} \cap \lbrace x | J_{\top,\rho}^{\ast}(x,T) = 0\rbrace$$
    - 結論：

      $$W_\top(x(t),t) \le W_\top(x(T),T)e^{-\lambda(t-T)} \Rightarrow dist(x(t), \mathcal{N}_\top(t)) \to 0$$

      永久苦滅

      $$\iff a = \top \land x \in \mathcal{N}_\top$$

      消えるのは $V$ 自体ではなく、最適残余価値 $J^{\ast}$ である。 $V \equiv 0$ と読む解釈は、生きたままでは実現不可能として退けられている。
- **定理27：名称のみ確認、定式化は未確認**
    - 著者ブログでは定理27は「無明起行」と紹介されている。快・不快統一定理という名称や報酬予測誤差の式は、公開資料と一致しない。定式化自体は公開論文で確認できないため、修正版として提示しない。
- **定理28：涅槃無我・型整合定理**
    - タグ付き直和

      $$\mathfrak{X} := (\sqcup_{a \prec \top} \lbrace a\rbrace \times X_a) \sqcup (\lbrace\top\rbrace \times \mathcal{B}_{alive})$$

      上で、

      $$\mathfrak{D}_{<\top} \cap Nir(T) = \emptyset$$

      $$(a,x) \in \mathfrak{D}_{<\top} \Rightarrow J_{a,\rho}^{\ast} > 0$$

      $(\top,x) \in Nir(T) \Rightarrow J_{\top,\rho}^{\ast} = 0$、 $PZS(a,x,T) \iff [a=\top \land x \in \mathcal{N}_\top(T)]$、 $\lnot Atman(d_N, \top)$。一切皆苦と涅槃寂静は排他的な型付き領域を支配する。
- **定理29：形式法体系無自性・不完備定理**
    - 条件29-A（有効性、算術的強さ、健全性）を満たす $\mathbb{T}_h$ について、真で決定不能な文 $G_h$ が存在する。

      $$\mathbb{T}_h \nvdash Con(\mathbb{T}_h)$$

      理論・機械依存の定数

      $$c_{h,U}$$

      による $K_U$ 天井がある。条件29-Bのもとで

      $$\forall a \, \lnot Atman(d_\mathbb{T},a)$$

      条件29-Cのもとで $Th(\mathbb{T}_0) \subsetneq Th(\mathbb{T}_1) \subsetneq \cdots$。弱い決定可能体系など条件を満たさない体系には適用されない。
- **定理30：エントロピー交換自我構成定理**
    - 条件30-Aから30-Cのもとで、空でない内省文字列 $m$ は一意の固定点 $S_m^{\ast}$ を選び、 $d_{SC}(G_m^n S_0, S_m^{\ast}) \le (q_F q_m)^n d_{SC}(S_0, S_m^{\ast})$。

      $$\mathfrak{E}_i[m] := (S_m^{\ast}, M(S_m^{\ast}), \pi_{c,m}^{(\ell),\ast})$$

      が言語・履歴相対的Ego配置になる。

      $$\Delta \mathcal{H}_{ego} = -\sum_{a>0} w_a I(Z_a;M|\mathcal{G}_{t_1}) \le 0$$

      $$\Delta S_{phys} = \sum_{a>0} w_a I(Z_a;M|\mathcal{G}_{t_1}) + \int\quad  \Pi \ge 0$$
- **定理31：内省言語閉包・低抽象度六道輪廻定理／数理言語罠定理**
    - 条件31-Aから31-Cのもとで、 $x(t) \in K_{\bar{a}}$（ $\forall t \ge 0$）、 $d(x(t),C_\ell) \le \sqrt{c_2/c_1} e^{-\lambda t} d(x_0,C_\ell)$。高抽象度目標集合 $H$ について $d(x(t),H) \ge \delta_H$。さらに条件31-D（6分割が空でないBorel集合で、粗視化過程が時間均一既約Markov連鎖）のもとで、 $Pr(Z_n = r \text{ i.o.}) = 1$、頻度 $\to \mu_r > 0$。数6自体に数学的内容はない。
- **定理32：未来TCZホメオスタシス絶対他力定理**
    - 条件32-Aから32-Cのもとで、 $G \in C_G(t)$（ $\forall t \ge t_0$）、 $d(x(t),C_G(t)) \le \sqrt{a_2/a_1} e^{-\lambda_G(t-t_0)} d(x(t_0),C_G(t_0)) \to 0$。到達時間上限 $T_\delta := t_0 + (1/\lambda_G)\max\lbrace0, \ln(\sqrt{a_2/a_1} d_0/\delta)\rbrace$。絶対他力は超自然力ではなく、再構成された閉ループが旧Egoの追加努力なしに収束するという操作的名称である。

## 定理33から40

- **定理33：未確認**
    - 公開資料に定式化なし。長い正式名称も公開論文からは検証できない。
- **定理34：未確認**
    - 公開資料に定式化なし。
- **定理35：未確認**
    - 公開資料に定式化なし。
- **定理36：未確認**
    - 公開資料に定式化なし。
- **定理37：未確認**
    - 公開資料に定理37としての定式化なし。コーチングの構造が定理8のコロラリーで触れられていることと、定理37としての定式化は別である。
- **定理38′：未確認**
    - 公開資料に $\Phi_A$、 $F_{phys}$、 $C^\dagger$ などの定義なし。定理15の公開版とも接続しないため、修正版として提示しない。
- **定理39：未確認**
    - 公開資料に定式化なし。提示された不等式も、定義だけからは従わない部分があるため、検証済みとしては採用しない。
- **定理40：未確認**
    - 公開資料に $G_n$ の成分や条件40-Aから40-Hの定式化なし。
