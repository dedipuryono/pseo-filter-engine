
import os

for root, _, files in os.walk("."):
    if any(skip in root for skip in ["node_modules", ".git", "dist", ".astro", ".wrangler"]):
        continue
    for fn in files:
        if fn.endswith((".astro", ".ts", ".js", ".json", ".py")) or fn == ".env":
            fp = os.path.join(root, fn)
            txt = open(fp, encoding="utf-8", errors="ignore").read()
            new_txt = txt.replace("godedi-20", "godedi-20").replace("godedi-20", "godedi-20")
            if new_txt != txt:
                open(fp, "w", encoding="utf-8").write(new_txt)
                print("Updated tag in:", fp)

slug_path = "web-app/src/pages/[slug].astro"
s = open(slug_path, encoding="utf-8").read()
s = s.replace("â€¢", "&bull;").replace("Check Price on Amazon", "Check Availability on Amazon &rarr;")

old_rel = """const relatedDevices = allDevices
  .filter((d) => d.brand_slug === device.brand_slug && d.slug !== device.slug)
  .slice(0, 6);"""

new_rel = """const relatedDevices = allDevices
  .filter((d) => d.brand_slug === device.brand_slug && d.slug !== device.slug)
  .slice(0, 6);

const sameCodeDevices = device.official_filter_code
  ? allDevices
      .filter((d) => d.slug !== device.slug && d.official_filter_code === device.official_filter_code)
      .slice(0, 6)
  : [];"""

if old_rel in s and "sameCodeDevices" not in s:
    s = s.replace(old_rel, new_rel)

maintenance_block = """    {/* Filter Maintenance & Replacement Schedule */}
    <section class="card">
      <h2 style="font-size: 18px; margin: 0 0 10px;">
        Maintenance Schedule & Seal Verification ({device.brand_name} {device.model_name})
      </h2>
      <ul style="margin: 0; padding-left: 20px; font-size: 14px;">
        <li style="margin-bottom: 6px;">
          <strong>Recommended Replacement Interval:</strong> {device.category === "air_purifier"
            ? "Every 6 to 12 months for True HEPA media (every 3 months for activated carbon pre-filters in high-dust or pet homes)."
            : "Every 3 to 6 months for washable pre-motor filters and every 12 months for exhaust HEPA filters."}
        </li>
        <li style="margin-bottom: 6px;">
          <strong>Airflow & Seal Check:</strong> Verify the rubber perimeter gasket sits flush against the housing frame so unfiltered air cannot bypass the media.
        </li>
        <li>
          <strong>Filter Reset Indicator:</strong> After installing the {device.official_filter_code || "replacement"} filter, hold the filter reset button for 3-5 seconds until the indicator light clears.
        </li>
      </ul>
    </section>

    {/* Synchronized FAQ Section */}"""

if "{/* Synchronized FAQ Section */}" in s and "Maintenance Schedule & Seal Verification" not in s:
    s = s.replace("{/* Synchronized FAQ Section */}", maintenance_block)

cross_code_block = """    {/* Cross-Device Same Filter Code Linking */}
    {sameCodeDevices.length > 0 && (
      <section class="card">
        <h2 style="font-size: 18px; margin: 0 0 12px;">
          Other Models Compatible With Filter #{device.official_filter_code}
        </h2>
        <div class="silo-grid">
          {sameCodeDevices.map((rel) => (
            <a href={`/${rel.slug}/`} class="silo-link">
              {rel.brand_name} {rel.model_name}
              <span style="display:block; font-size:11.5px; color:var(--muted); font-weight:400;">
                {rel.brand_name} &bull; Shared Filter #{rel.official_filter_code}
              </span>
            </a>
          ))}
        </div>
      </section>
    )}

    {/* Automated Brand Silo Internal Linking */}"""

if "{/* Automated Brand Silo Internal Linking */}" in s and "sameCodeDevices.length" not in s:
    s = s.replace("{/* Automated Brand Silo Internal Linking */}", cross_code_block)

open(slug_path, "w", encoding="utf-8").write(s)
print("Upgrade [slug].astro pada filters.godedi.net selesai!")
