# Publish to your existing GitHub repository

The ZIP contains a single project folder and no `.git` history. Do not run `git push --force`. Clone your existing repository first so its README, license and history are preserved until you explicitly review changes.

On Kali, after placing the ZIP in `~/Downloads`:

```bash
cd ~/Downloads
unzip enterprise-quantum-readiness.zip
mkdir -p ~/github
cd ~/github
git clone https://github.com/Armin-hamidi/enterprise-quantum-readiness.git
cd enterprise-quantum-readiness
cp -a ~/Downloads/enterprise-quantum-readiness/. .
git status
python3 -m unittest discover -s tests -v
python3 scripts/analyze.py
```

The copy overwrites same-named files in the clone, not its `.git` directory. Review `git diff` and the new files; if you already have valuable content or a different license, reconcile it before copying/committing. Review the AI disclosure, author metadata and all report assumptions. Reproduce the OpenSSL lab with `python3 labs/run_labs.py --iterations 20 --output results/lab-local` if OpenSSL 3.5+ is available. The PDF is a snapshot of the included reference results; add your own results separately or update the report if needed.

```bash
git add .
git diff --cached --stat
git commit -m "Add enterprise PQC migration case study and reproducible labs"
git push -u origin HEAD
```

Use your normal GitHub authentication (credential manager, SSH or personal access token via prompt); never paste a token into a command or commit it. If the clone fails because the repository does not exist, create a repository (not a Projects board) at https://github.com/new and retry. If your clone has an existing local folder, use that folder instead of cloning over it. Check GitHub Actions and README rendering after upload. Workflow modification may require appropriate token permissions.

Suggested About description: Risk-based post-quantum cryptography migration case study for financial infrastructure, with synthetic inventory, dependency analysis and reproducible local PQC experiments.

Suggested topics: post-quantum-cryptography, quantum-security, cryptography, crypto-agility, risk-assessment, enterprise-security, nist, ml-kem, ml-dsa, pki, python, financial-security.
