import Link from "next/link";

import LocaleSelector from "@/components/LocaleSelector/LocaleSelector";
import type { NavbarSettings } from "@/lib/cms/types";

export default function Navbar({ settings }: { settings: NavbarSettings }) {
  const { brand, links, primary_action, locale_label, locale_links } = settings;
  const navigationLinks = links.map((link) => (
    <li key={`${link.href}:${link.label}`}><a href={link.href}>{link.label}</a></li>
  ));
  const action = primary_action && (
    <a className="btn btn-primary site-navbar-action" href={primary_action.href}>{primary_action.label}</a>
  );

  return (
    <header className="site-navbar">
      <div className="site-navigation-wrap site-navbar-inner">
        <Link href="/" className="site-wordmark" aria-label={`${brand} home`}>{brand}</Link>
        <div className="site-navbar-desktop">
          {links.length > 0 && <nav aria-label="Primary"><ul>{navigationLinks}</ul></nav>}
          <div className="site-navbar-actions">
            <LocaleSelector label={locale_label} links={locale_links} />
            {action}
          </div>
        </div>
        <details className="site-navbar-mobile">
          <summary className="site-mobile-trigger"><span aria-hidden="true" />Menu</summary>
          <div className="site-mobile-panel">
            {links.length > 0 && <nav aria-label="Mobile navigation"><ul>{navigationLinks}</ul></nav>}
            <LocaleSelector label={locale_label} links={locale_links} />
            {action}
          </div>
        </details>
      </div>
    </header>
  );
}
