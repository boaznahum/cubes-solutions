# The reserve in Google Cloud: your part

**Done on 2026-12-26: it exists and works.** A test clip picture takes 1.5 seconds there, 1.4 on your computer at home. It is used only when that one is out. Then Claude asks you in the chat of "Cloud hardware (reserve)", with the price, and starts only after your yes there.

**To see the secret again,** in <https://shell.cloud.google.com>, at a computer. Never paste it into a chat:

```
gcloud secrets versions access latest --secret=gate-key --project=$(gcloud projects list --filter=labels.purpose=cube-cloud-hw --format='value(projectId)')
```

**To get a new secret, if somebody saw the old one:** free, about a minute. Paste this line in <https://shell.cloud.google.com>, at a computer, and type `yes`:

```
cd $(mktemp -d) && git clone -q --depth 1 https://github.com/boaznahum/cubes-solutions && bash cubes-solutions/tools/cloud-hw/secret.sh
```

It says **READY** and shows the new secret. Copy it into the form that Claude opens, never into a chat. The old one stops working at once.

**To remove everything:** the last line of this page.

## The setup, if it is ever needed again

About 10 minutes, once, at a computer. Half of it is waiting.

**A computer is needed, not a tablet or a phone:** there Google says "Mobile browser not supported", and the black window never opens (tried 2026-12-26).

**What it costs:** idle, about 1 cent a month for storage. While it draws, about $1 an hour, and about 25 cents after each job until Google switches it off. One machine at most. If a month reaches half of 20 (dollars, or the money of your Google account), Google sends you an e-mail, and again at 20. The e-mail only warns; it doesn't stop anything.

1. Open <https://shell.cloud.google.com>, with the Google account that you use for Google Cloud.
   *You see a black window at the bottom. If Google asks "Authorize", click it.*
2. Paste this line there and press Enter:

   ```
   cd $(mktemp -d) && git clone -q --depth 1 https://github.com/boaznahum/cubes-solutions && bash cubes-solutions/tools/cloud-hw/setup.sh
   ```

   *You see a short list of what it makes. If you have more than one billing account, it asks for a number first.*
3. Type `yes` and press Enter.
   *You see "1 of 5" to "5 of 5", for 5 to 10 minutes. Leave the window open.*
4. It says **READY**, with an ADDRESS and a SECRET. Send Claude the ADDRESS in the chat.
   *Claude opens a form for the secret.*
5. Copy the SECRET into that form and save. Never into a chat.
   *That's all. Claude draws one small test picture and tells you what it cost.*

**It says STOPPED?** Send Claude the last lines, without the secret. Pasting the same line again is safe: it goes on where it stopped.

**To remove everything:** the same line, with `remove.sh` instead of `setup.sh`, and `yes`. Your other Google projects are not touched.
