import Link from "next/link";

import LocaleSelector from "@/components/LocaleSelector/LocaleSelector";
import type { NavbarSettings } from "@/lib/cms/types";

export default function Navbar({ settings, preview }: { settings: NavbarSettings; preview?: boolean }) {
  const { brand, sticky, links, primary_action, locale_label, locale_links } = settings;
  const navigationLinks = links.map((link) => (
    <li key={link.edit_path ?? `${link.href}:${link.label}`}><a href={link.href} data-preview-path={link.edit_path}>{link.label}</a></li>
  ));
  const action = primary_action && (
    <a className="btn btn-primary site-navbar-action" href={primary_action.href} data-preview-path={primary_action.edit_path}>{primary_action.label}</a>
  );

  return (
    <header className={sticky === true ? "site-navbar site-navbar-sticky" : "site-navbar"}>
      <div className="site-navigation-wrap site-navbar-inner">
        <Link href="/" className="site-wordmark" aria-label={`${brand} home`} data-preview-path={preview ? "brand" : undefined}>{brand}</Link>
        <div className="site-navbar-desktop">
          {links.length > 0 && <nav aria-label="Primary"><ul>{navigationLinks}</ul></nav>}
          <div className="site-navbar-actions">
            <LocaleSelector label={locale_label} links={locale_links} preview={preview} />
            {action}
          </div>
        </div>
        <details className="site-navbar-mobile">
          <summary className="site-mobile-trigger"><span aria-hidden="true" />Menu</summary>
          <div className="site-mobile-panel">
            {links.length > 0 && <nav aria-label="Mobile navigation"><ul>{navigationLinks}</ul></nav>}
            <LocaleSelector label={locale_label} links={locale_links} preview={preview} />
            {action}
          </div>
        </details>
      </div>
    </header>
  );
}
