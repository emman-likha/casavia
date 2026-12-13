import type { NavigationLink } from "@/lib/cms/types";

export default function LocaleSelector({ label, links, preview }: { label: string; links: NavigationLink[]; preview?: boolean }) {
  return (
    <details className="site-locale">
      <summary className="site-locale-trigger" aria-label={`Language and region: ${label}`}>
        <span className="site-globe" aria-hidden="true" />
        <span>{label}</span>
        <span className="site-chevron" aria-hidden="true" />
      </summary>
      <ul className="site-locale-options">
        <li aria-current="true" data-preview-path={preview ? "locale_label" : undefined}>{label}</li>
        {links.map((link) => (
          <li key={link.edit_path ?? `${link.href}:${link.label}`}><a href={link.href} data-preview-path={link.edit_path}>{link.label}</a></li>
        ))}
      </ul>
    </details>
  );
}
