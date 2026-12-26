export const initials=name=>name.trim().split(/\s+/).filter(Boolean).map(w=>w[0].toUpperCase()).join('');

