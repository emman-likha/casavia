import Link from "next/link";

import LocaleSelector from "@/components/LocaleSelector/LocaleSelector";
import type { FooterSettings, NavbarSettings } from "@/lib/cms/types";

export default function Footer({ settings, navbar, year, preview }: { settings: FooterSettings; navbar: NavbarSettings; year: number; preview?: boolean }) {
  const linkGroups = [
    { label: "Explore", links: settings.explore_links },
    { label: "Topics", links: settings.topic_links },
  ];

  return (
    <footer className="site-footer" id="contact">
      <div className="site-navigation-wrap">
        <div className="site-footer-grid">
          <div id="about">
            <Link href="/" className="site-wordmark" aria-label={`${navbar.brand} home`}>{navbar.brand}</Link>
            {settings.description && <p className="site-footer-description" data-preview-path={preview ? "description" : undefined}>{settings.description}</p>}
            {(settings.email || settings.phone || settings.address) && (
              <address className="site-footer-contact">
                {settings.email && <a href={`mailto:${settings.email}`} data-preview-path={preview ? "email" : undefined}>{settings.email}</a>}
                {settings.phone && <a href={`tel:${settings.phone.replace(/[^+\d]/g, "")}`} data-preview-path={preview ? "phone" : undefined}>{settings.phone}</a>}
                {settings.address && <span data-preview-path={preview ? "address" : undefined}>{settings.address}</span>}
              </address>
            )}
            {settings.social_links.length > 0 && (
              <ul className="site-footer-social" aria-label="Social links">
                {settings.social_links.map((link) => (
                  <li key={link.edit_path ?? `${link.href}:${link.label}`}><a href={link.href} data-preview-path={link.edit_path}>{link.label}</a></li>
                ))}
              </ul>
            )}
          </div>
          {linkGroups.filter(({ links }) => links.length > 0).map(({ label, links }) => (
            <nav aria-label={label} key={label}>
              <p className="site-footer-heading">{label}</p>
              <ul className="site-footer-links">
                {links.map((link) => (
                  <li key={link.edit_path ?? `${link.href}:${link.label}`}><a href={link.href} data-preview-path={link.edit_path}>{link.label}</a></li>
                ))}
              </ul>
            </nav>
          ))}
          <div>
            <p className="site-footer-heading">Language &amp; region</p>
            <LocaleSelector label={navbar.locale_label} links={navbar.locale_links} />
          </div>
        </div>
        <div className="site-footer-bottom">
          <p>© {year} {navbar.brand}. All rights reserved.</p>
          {settings.legal_links.length > 0 && (
            <ul className="site-footer-legal" aria-label="Legal links">
              {settings.legal_links.map((link) => (
                <li key={link.edit_path ?? `${link.href}:${link.label}`}><a href={link.href} data-preview-path={link.edit_path}>{link.label}</a></li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </footer>
  );
}
