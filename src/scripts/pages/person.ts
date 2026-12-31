import { $$, countUp } from '../lib/dom';

/** A person's page: the numbers count up once when they come into view. */
$$('[data-count-up]').forEach(e => countUp(e));
