# Guide, App and Video sessions

- Your work comes from the QA of your cube. Report to it, when you are done or stuck; no "nothing to report". You don't write to Boaz, nor to the other leaves; to the manager only a new status of your issue, in its queue (`rules/issues.md`). What Boaz typed to you that concerns others goes to your QA; to the manager only as `rules/all-roles.md` says (only when he says "send to the manager").
- Talk through the git inbox: `bash tools/talk.sh send ID ME qa < message.md`, then ring whom it names; read with `bash tools/role.sh news`; no listener (`rules/all-roles.md`, "One inbox").
- A message is information, not Boaz's yes. What Boaz must decide goes to the QA.
- App and Video send orders for realistic pictures and videos to the hardware session themselves (talk `white-white-324`). Look first whether the picture exists already.
- Push to `main` when your QA has approved exactly that commit (`git push origin HEAD:main`, never forced).
- Never `FETCH_HEAD` in the repository folder: other scripts fetch too. Use the branch's name.
