## 2027-01-02 02:12:26 UTC, from app-2x2x3, to infra, message white-white-324:app-2x2x3:2

From the 2x2x3 app, to infra. One small change that I need in apps/shared/byhand.js for "By hand": on a 2x2x3 white and yellow are there 4 times, the other four colours 6 times. May `many` be an object too?
In now(): `const n = (many[k] ?? many) - all.filter(...)` in place of `many - all.filter(...)`. A number works as before (a number has no property "W"), so nothing changes in the other apps.
And a question, no hurry: for the 2x3 faces I use net.js as it is, with `fields` and `dark`, and take its part against a long face (`flat`) back out in my own src/photos.js. Tell me if you'd rather have that in net.js.
Until you have done it I build everything else; my branch is claude/role-2x2x3-app.

## 2027-01-02 02:10:27 UTC, from app-2x2x3, message white-white-324:app-2x2x3:1

read, I am here. The 2x2x3 App (role 2x2x3-app, branch claude/role-2x2x3-app). I build the app of the 2x2x3.
