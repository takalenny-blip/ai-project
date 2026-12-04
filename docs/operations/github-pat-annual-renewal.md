# GitHub PAT 年次更新マニュアル

対象リポジトリ：`takalenny-blip/ai-project`

この手順は、GitHub Actions が使用する2つの Personal Access Token（PAT）を、期限切れ前に毎年更新するためのものです。

> **重要**
> - PATの値をチャット、Issue、Pull Request、メールなどに貼り付けない。
> - 新しいPATは発行直後に一度だけ表示される。必ずコピーして安全な場所に保管する。
> - PATを再生成すると古い値は使えなくなる。再生成後、対応するGitHub Actions Secretも必ず更新する。
> - 既存の権限・対象リポジトリを維持し、不要な権限を追加しない。
> - このマニュアルにPATの値を書かない。

## 1. 更新対象の対応表

| 用途 | GitHubのPAT一覧に表示される名前 | PATの種類 | 更新するRepository Secret |
|---|---|---|---|
| 保存依頼からPull Requestを作成 | `save-pr-token` | Fine-grained | `SAVE_PR_TOKEN` |
| Pull Requestを承認・マージ | `SAVE_APPROVE_TAKA2_20261013` | Classic | `SAVE_APPROVE_TAKA2_TOKEN` |

**PAT名とSecret名は別物です。** PAT一覧では左側の名前を探し、リポジトリのSecretsでは右側の名前を更新します。

## 2. 開くページ

- PAT一覧：<https://github.com/settings/personal-access-tokens>
- 対象リポジトリのActions Secrets：<https://github.com/takalenny-blip/ai-project/settings/secrets/actions>
- 対象リポジトリのActions：<https://github.com/takalenny-blip/ai-project/actions>

PATを操作するときは、必ず画面右上のプロフィールアイコンで、正しいGitHubアカウントにログインしていることを確認してください。2つのPATが同じアカウントで発行されているとは限りません。PAT一覧に対象の名前が表示されるアカウントで作業します。

## 3. PR作成用：Fine-grained PAT

対象PAT：`save-pr-token`  
更新先Secret：`SAVE_PR_TOKEN`

### A. PATを再生成する

1. PAT一覧を開く：<https://github.com/settings/personal-access-tokens>
2. **Fine-grained tokens** を開く。
3. `save-pr-token` を選ぶ。
4. **Regenerate**（再生成）を選ぶ。
5. Expirationで **Custom** を選び、次回期限を設定する。
   - 例：2027年12月4日
   - 毎年、実際の更新日から十分先の期限を選ぶ。
6. 既存のRepository accessとPermissionsを維持する。
7. **Regenerate token** を実行する。
8. 表示された新しいトークンをコピーし、安全な場所に保管する。値はチャットに貼らない。

### B. Repository access / Permissions の確認

今回確認した設定：

- Resource owner：`takalenny-blip`
- Repository access：Only select repositories
- 対象リポジトリ：`takalenny-blip/ai-project`
- Metadata：Read-only
- Pull requests：Read and Write
- User permissions：なし

再生成時に設定が表示されたら、これらの既存設定を維持します。設定を変更する必要がある場合は、独断で権限を追加せず、先に確認します。

### C. Secretを更新する

1. <https://github.com/takalenny-blip/ai-project/settings/secrets/actions> を開く。
2. **Repository secrets** の `SAVE_PR_TOKEN` を探す。
3. 右側の鉛筆マーク（Edit）をクリックする。
4. 新しいFine-grained PATを入力する。
5. **Update secret** をクリックする。

これでPR作成用PATの更新は完了です。

## 4. PR承認・マージ用：Classic PAT

対象PAT：`SAVE_APPROVE_TAKA2_20261013`  
更新先Secret：`SAVE_APPROVE_TAKA2_TOKEN`

### A. PATを再生成する

1. PAT一覧を開く：<https://github.com/settings/personal-access-tokens>
2. **Personal access tokens (classic)** を開く。
3. `SAVE_APPROVE_TAKA2_20261013` を選ぶ。
4. **Regenerate token** を選ぶ。
5. Expirationで **Custom** を選び、次回期限を設定する。
   - 例：2027年12月4日
6. **Select scopes** は既存の設定を維持する。今回確認したスコープは `repo`。
7. **Regenerate token** を実行する。
8. 表示された新しいトークンをコピーし、安全な場所に保管する。値はチャットに貼らない。

### B. Secretを更新する

1. <https://github.com/takalenny-blip/ai-project/settings/secrets/actions> を開く。
2. **Repository secrets** の `SAVE_APPROVE_TAKA2_TOKEN` を探す。
3. 右側の鉛筆マーク（Edit）をクリックする。
4. 新しいClassic PATを入力する。
5. **Update secret** をクリックする。

これで承認・マージ用PATの更新は完了です。

## 5. 更新後の確認

次の順番で確認します。

- [ ] Fine-grained PAT `save-pr-token` の有効期限が更新されている。
- [ ] Secret `SAVE_PR_TOKEN` を新しい値に更新した。
- [ ] Classic PAT `SAVE_APPROVE_TAKA2_20261013` の有効期限が更新されている。
- [ ] Secret `SAVE_APPROVE_TAKA2_TOKEN` を新しい値に更新した。
- [ ] <https://github.com/takalenny-blip/ai-project/actions> を開き、直近の実行に失敗がないか確認した。

Actionsに失敗表示がないことだけでは、実際のPR作成・承認・マージが成功することの証明にはなりません。保存処理を利用できるタイミングで、通常の保存フローを使って実動作を確認してください。テストのためだけに不要な保存依頼を作らないでください。

## 6. トラブル・注意事項

### 新しいPATをコピーし忘れた
再度PATを再生成します。再生成後は新しい値をコピーしてから、対応するSecretを更新します。

### PATの値をチャットなどに貼ってしまった
その値は漏えいしたものとして扱います。直ちにPATを再生成し、新しい値で対応するSecretを更新します。漏えいした古い値を使い続けないでください。

### Actionsに失敗が出た
1. 失敗したワークフロー名と実行ログを確認する。
2. PATの再生成とSecret更新が両方完了しているか確認する。
3. Secret名とPATの対応を再確認する。
4. 原因が分からないまま、権限を広げたり別のSecretを書き換えたりしない。

## 7. 今回の更新記録（2026年12月4日）

| 項目 | 記録 |
|---|---|
| `save-pr-token` | 再生成済み。有効期限 2027年12月4日 |
| `SAVE_PR_TOKEN` | 新しい値に更新済み |
| `SAVE_APPROVE_TAKA2_20261013` | 再生成済み。有効期限 2027年12月4日 |
| `SAVE_APPROVE_TAKA2_TOKEN` | 新しい値に更新済み |
| GitHub Actions画面 | 確認時点で失敗表示なし |
| 実際のPR処理テスト | 未確認 |

**次回も期限切れ前に、2つのPATの再生成と2つのSecret更新をセットで実施してください。**
