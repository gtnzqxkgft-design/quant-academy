// The former version (web/, exams and Python labs) is served under ./v1/ only when the build says so, because it is built
// apart (vercel.json): VITE_QA_V1=oui. Without it, no link leads there and the screens say where these things are.

export const WITH_V1: boolean = import.meta.env.VITE_QA_V1 === 'oui';
