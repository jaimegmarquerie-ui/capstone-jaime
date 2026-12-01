// n8n "Code" node (mode: Run Once for Each Item), placed AFTER the AI node.
// The AI only classifies and extracts the dismissal date. This code decides urgency and the checklist.
// Expected input fields: category, dismissal_date (YYYY-MM-DD or null), received_date, text

const HOLIDAYS = new Set([
  '2025-12-08', '2025-12-24', '2025-12-25', '2025-12-31', '2026-01-01', '2026-01-06', '2026-04-03', '2026-05-01',
  '2026-08-15', '2026-10-12', '2026-11-02', '2026-12-07', '2026-12-08', '2026-12-24', '2026-12-25', '2026-12-31',
]); // weekends + national holidays + 24/31 Dec (art. 182 LOPJ). August counts for dismissals.
// Regional/local holidays are missing: a real firm must use the court calendar

function isBusinessDay(d) {
  const day = d.getUTCDay();
  return day !== 0 && day !== 6 && !HOLIDAYS.has(d.toISOString().slice(0, 10));
}
function addBusinessDays(start, n) {
  const d = new Date(start + 'T00:00:00Z');
  let added = 0;
  while (added < n) { d.setUTCDate(d.getUTCDate() + 1); if (isBusinessDay(d)) added++; }
  return d;
}
function businessDaysBetween(fromIso, toDate) {
  const d = new Date(fromIso + 'T00:00:00Z');
  let count = 0;
  while (d < toDate) { d.setUTCDate(d.getUTCDate() + 1); if (isBusinessDay(d)) count++; }
  return count;
}

const CHECKLIST = {
  dismissal: ['Carta de despido', 'Contrato de trabajo', 'Últimas 3 nóminas', 'Informe de vida laboral'],
  wage_claim: ['Contrato de trabajo', 'Nóminas del periodo reclamado', 'Registro de jornada si existe'],
  working_conditions: ['Comunicación de la empresa', 'Contrato de trabajo', 'Última nómina'],
  other: ['Breve descripción del caso'],
};

const input = $json;
const category = CHECKLIST[input.category] ? input.category : 'other';
let deadline = null, businessDaysLeft = null, urgency = 'normal';

if (category === 'dismissal' && input.dismissal_date) {
  const dl = addBusinessDays(input.dismissal_date, 20); // art. 59.3 Estatuto de los Trabajadores
  deadline = dl.toISOString().slice(0, 10);
  businessDaysLeft = businessDaysBetween(input.received_date, dl);
  urgency = businessDaysLeft < 5 ? 'URGENT' : 'priority';
} else if (category === 'dismissal') {
  urgency = 'URGENT: ask the dismissal date today';
}

const draft = `Hola, gracias por escribirnos. Para estudiar tu caso necesitamos: ${CHECKLIST[category].join(', ')}. `
  + (urgency.startsWith('URGENT') ? 'Tu caso tiene un plazo legal muy corto: te llamaremos hoy. ' : 'Te contactaremos en 24-48 horas. ')
  + 'Este mensaje no es asesoramiento jurídico. Un abogado revisará tu consulta.';

return {
  json: {
    ...input,
    category,
    filing_deadline: deadline,
    business_days_left: businessDaysLeft,
    urgency,
    documents_to_request: CHECKLIST[category],
    draft_reply_for_lawyer_approval: draft,
  },
};
