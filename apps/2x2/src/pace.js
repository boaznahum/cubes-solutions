// All the times of the guiding, in one place (Boaz, issue 95): those of all apps, ../../shared/pace.js. A time that must be another one in this app comes in here: pace({ turn: 900 }).
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  flash: 800,             // one flash of an outline, while its sentence is said (#202)
  outlineNamed: 400,      // such an outline comes quickly, so that it can flash
});
