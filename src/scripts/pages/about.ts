import { $$, whenNear } from '../lib/dom';
import { collage } from '../lib/collage';

/** About page: the collage starts at once; the drawings load their scripts only when they are close to the screen. */
$$('.collage').forEach(collage);
whenNear('.sync-wave', async all => { const { syncWave } = await import('../lib/sync-wave'); all.forEach(syncWave); });
whenNear('.location-maps, .location-head', async () => {
  const { locationMap, locationTitle } = await import('../lib/location');
  $$('.location-maps').forEach(locationMap);
  $$('.location-head').forEach(locationTitle);
});
