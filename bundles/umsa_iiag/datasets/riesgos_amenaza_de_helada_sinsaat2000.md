---
type: "Dataset"
title: "ucr_Amenaza_helada_SINSAAT2000"
description: "Capa vectorial Riesgos:Amenaza de Helada - SINSAAT2000 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/metadata.json"
    title: "Metadatos de Riesgos:Amenaza de Helada - SINSAAT2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ucr_Amenaza_helada_SINSAAT2000"
    alt_label:
      - "Riesgos:Amenaza de Helada - SINSAAT2000"
      - "geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 163032
      sha256: "1c50db04ff0e469d5252c2dc82898c92c8c2dcbccab02f81e66ab2f8ddd87157"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 362063
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72264
      sha256: "8a302928f8eb42ca9edadfc4627c8c656a37025872b496999dd2e834b760d566"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642155, -22.906144, -57.451225, -9.674005]
---

# ucr_Amenaza_helada_SINSAAT2000

Capa vectorial Riesgos:Amenaza de Helada - SINSAAT2000 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Amenaza de Helada - SINSAAT2000`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.642155, -22.906144, -57.451225, -9.674005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_amenaza_de_helada_sinsaat2000`).
[^metadata]: Metadatos de Riesgos:Amenaza de Helada - SINSAAT2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_amenaza_de_helada_sinsaat2000/datapackage.json`).
