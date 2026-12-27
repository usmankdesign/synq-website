/**
 * contact-mail: sends the contact form's enquiries by email.
 *
 * Pages Functions can't use an email binding, so `functions/api/contact.ts` hands each validated enquiry to this
 * Worker through the service binding CONTACT_MAIL. It has no public address: only a service binding reaches it.
 * No key is stored anywhere. Bindings: EMAIL (send email), CONTACT_TO (recipient), CONTACT_FROM (sender).
 */
export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return new Response(null, { status: 405 });
    const { subject, html, text, reply_to: replyTo } = await request.json();
    try {
      await env.EMAIL.send({
        to: env.CONTACT_TO, from: { email: env.CONTACT_FROM, name: 'Synq website' }, replyTo, subject, html, text,
      });
      return Response.json({ ok: true });
    } catch (error) {
      console.error('contact-mail', error.code, error.message);
      return Response.json({ ok: false }, { status: 502 });
    }
  },
};
