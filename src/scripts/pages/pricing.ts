import { $$ } from '../lib/dom';
import { agentDemo } from '../lib/agent-demo';
import { offerDialogs } from '../lib/offer-card';
import { tabSwitch } from '../lib/tab-switch';

/** Pricing page: one file for its three parts, which is smaller than a file for each. */
offerDialogs();
$$('.tab-switch').forEach(tabSwitch);
$$('.agent-demo').forEach(agentDemo);
