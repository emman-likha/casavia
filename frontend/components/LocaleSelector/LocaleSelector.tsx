import type { NavigationLink } from "@/lib/cms/types";

export default function LocaleSelector({ label, links }: { label: string; links: NavigationLink[] }) {
  return (
    <details className="site-locale">
      <summary className="site-locale-trigger" aria-label={`Language and region: ${label}`}>
        <span className="site-globe" aria-hidden="true" />
        <span>{label}</span>
        <span className="site-chevron" aria-hidden="true" />
      </summary>
      <ul className="site-locale-options">
        <li aria-current="true">{label}</li>
        {links.map((link) => (
          <li key={`${link.href}:${link.label}`}><a href={link.href}>{link.label}</a></li>
        ))}
      </ul>
    </details>
  );
}
